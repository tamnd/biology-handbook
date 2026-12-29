package main

import (
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run.
func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// With 850 deaths among 6,039 people a group of 280 has 280 x 850 / 6039 =
// 39.41 deaths in the mean. The standard deviation of the hypergeometric
// distribution is 5.68. The mean of the deals may be off by 4 standard errors,
// and the variance too (its relative error is close to the root of 2 over the
// deals): with a new seed a correct program fails about once in 8,000 times.
func TestMeanAndSpread(t *testing.T) {
	const deals = 40000
	mean, sd := spread(6039, 850, 280)
	if math.Abs(mean-39.41) > 0.005 || math.Abs(sd-5.68) > 0.005 {
		t.Errorf("mean %.3f and standard deviation %.3f, want 39.41 and 5.68", mean, sd)
	}
	rng := source(1)
	sum, squares := 0.0, 0.0
	for range deals {
		n := float64(deal(rng, 6039, 850, 280))
		sum += n
		squares += (n - mean) * (n - mean)
	}
	t.Logf("mean %.3f, exact %.3f; variance %.2f, exact %.2f", sum/deals, mean, squares/deals, sd*sd)
	if got := sum / deals; math.Abs(got-mean) > 4*sd/math.Sqrt(deals) {
		t.Errorf("the mean of the deals is %.3f, want %.3f", got, mean)
	}
	if got := squares / deals; math.Abs(got/(sd*sd)-1) > 4*math.Sqrt(2.0/deals) {
		t.Errorf("the variance of the deals is %.2f, want %.2f", got, sd*sd)
	}
}

// The chances from logarithms agree with fractions of whole numbers, and they
// give the mean and the standard deviation of the formula.
func TestTheChances(t *testing.T) {
	choose := func(n, k int) *big.Int { return new(big.Int).Binomial(int64(n), int64(k)) }
	total, mean, square := 0.0, 0.0, 0.0
	for n := range 281 {
		p := exactly(6039, 850, 280, n)
		total += p
		mean += p * float64(n)
		square += p * float64(n) * float64(n)
		if n > 60 {
			continue
		}
		want, _ := new(big.Rat).SetFrac(new(big.Int).Mul(choose(850, n), choose(5189, 280-n)), choose(6039, 280)).Float64()
		if math.Abs(p/want-1) > 1e-9 {
			t.Errorf("%d deaths: the chance is %g, want %g", n, p, want)
		}
	}
	m, sd := spread(6039, 850, 280)
	if math.Abs(total-1) > 1e-9 || math.Abs(mean-m) > 1e-7 || math.Abs(math.Sqrt(square-mean*mean)-sd) > 1e-6 {
		t.Errorf("total %g, mean %g, standard deviation %g, want 1, %g, %g", total, mean, math.Sqrt(square-mean*mean), m, sd)
	}
}

// A small town that a reader can count by hand: 5 people, 2 deaths, a group of
// 2. Of the 10 ways to choose the group, 3 have no death, 6 have one and 1 has
// two. In 40,000 deals each share may be off by 4 standard errors, at most
// 0.01.
func TestSmallTown(t *testing.T) {
	want := []float64{0.3, 0.6, 0.1}
	var seen [3]float64
	rng := source(2)
	for range 40000 {
		seen[deal(rng, 5, 2, 2)]++
	}
	for n, w := range want {
		if got := exactly(5, 2, 2, n); math.Abs(got-w) > 1e-12 {
			t.Errorf("%d deaths: the chance is %g, want %g", n, got, w)
		}
		if got := seen[n] / 40000; math.Abs(got-w) > 0.01 {
			t.Errorf("%d deaths: a share of %g, want %g", n, got, w)
		}
	}
	// No death is lost: when the group is the whole town, it gets them all.
	if got := deal(rng, 6039, 850, 6039); got != 850 {
		t.Errorf("the whole town has %d deaths, want 850", got)
	}
}

func TestInWords(t *testing.T) {
	for _, c := range []struct {
		p    float64
		want string
	}{{0.113, "11 in 100"}, {0.004, "about 1 in 250"}, {1.0 / 1234567, "about 1 in 1,200,000"}, {0, "0"}} {
		if got := inWords(c.p); got != c.want {
			t.Errorf("%g is %q, want %q", c.p, got, c.want)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-deals", "2000", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for _, name := range []string{"deals.csv", "result.txt", "summary.json"} {
		one, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		two, _ := os.ReadFile(filepath.Join(dirs[1], name))
		if string(one) != string(two) {
			t.Errorf("%s: two runs with one seed differ", name)
		}
		if name == "result.txt" && !strings.Contains(string(one), "not made by lot") {
			t.Error("the result does not say that the groups were not made by lot")
		}
	}
	for _, args := range [][]string{{"-inoculated", "0"}, {"-usual", "0"}, {"-died", "281"}, {"-usual-died", "-1"}, {"-deals", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
