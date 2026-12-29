package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 9)) }

// The test makes every sequence of up to 7 draws from small worlds and adds up
// the chances. The mean number of kinds is the sum of 1 - (1 - p)^n, and the
// spread agrees too. No chance is used.
func TestEverySequence(t *testing.T) {
	for _, p := range [][]float64{{1}, {0.5, 0.5}, {0.7, 0.2, 0.1}, {0.4, 0.3, 0.2, 0.1}, {0.9, 0.1, 0}} {
		ways := 1
		for n := 0; n <= 7; n++ {
			mean, squares := 0.0, 0.0
			for code := range ways {
				chance, count, seen := 1.0, 0.0, make([]bool, len(p))
				for c, j := code, 0; j < n; c, j = c/len(p), j+1 {
					k := c % len(p)
					chance *= p[k]
					if !seen[k] {
						seen[k] = true
						count++
					}
				}
				mean += chance * count
				squares += chance * count * count
			}
			if got := expected(p, n); math.Abs(got-mean) > 1e-12 {
				t.Errorf("%v, %d draws: mean %g, want %g", p, n, got, mean)
			}
			if got := spread(p, n); math.Abs(got*got-(squares-mean*mean)) > 1e-12 {
				t.Errorf("%v, %d draws: variance %g, want %g", p, n, got*got, squares-mean*mean)
			}
			ways *= len(p)
		}
	}
}

// The mean count of 1,000 samples agrees with the exact mean, for four worlds and
// four sizes.
func TestMeanCount(t *testing.T) {
	const samples = 1000
	for i, p := range [][]float64{shares(150, 1), shares(60, 1), shares(60, 0), shares(100, 2)} {
		rng := source(uint64(i))
		sums := map[int]float64{10: 0, 100: 0, 300: 0, 1000: 0}
		for range samples {
			found, _ := draw(rng, p, 1000)
			for n := range sums {
				sums[n] += float64(found[n]) / samples
			}
		}
		for n, got := range sums {
			want, se := expected(p, n), spread(p, n)/math.Sqrt(samples)
			t.Logf("world %d, %d fossils: mean %.3f, exact %.3f", i+1, n, got, want)
			if math.Abs(got-want) > limit*se+1e-9 {
				t.Errorf("world %d, %d fossils: mean %g, want %g with standard error %g", i+1, n, got, want, se)
			}
		}
	}
}

// The mean count never falls and never passes the number of kinds, for chances
// that lie anywhere from 0 to 1. Each new draw adds no more than the one before.
// The same holds for the count in one sample: it never falls and never passes S.
func TestNeverFallsAndStaysBelow(t *testing.T) {
	rng := source(10)
	worlds := [][]float64{shares(150, 1), shares(60, 0), {0, 1, 0.5}, {0}, {1}}
	for range 200 {
		p := make([]float64, 1+rng.IntN(30))
		for i := range p {
			p[i] = rng.Float64()
		}
		worlds = append(worlds, p)
	}
	for _, p := range worlds {
		step := math.Inf(1)
		for n := range 400 {
			a, b := expected(p, n), expected(p, n+1)
			if b < a-1e-12 || b > float64(len(p))+1e-12 || b-a > step+1e-12 {
				t.Fatalf("%d kinds: the mean goes from %g to %g at %d draws", len(p), a, b, n)
			}
			step = b - a
		}
	}
	for range 200 {
		p := shares(1+rng.IntN(80), 3*rng.Float64())
		found, kinds := draw(rng, p, 500)
		seen := map[int]bool{}
		for j, k := range kinds {
			seen[k] = true
			if found[j+1] < found[j] || found[j+1] > len(p) || found[j+1] != len(seen) {
				t.Fatalf("the count goes from %d to %d with %d kinds", found[j], found[j+1], len(p))
			}
		}
	}
}

// With constant true variety, a larger sample still finds more kinds: each world
// shows more after twice the draws, and reaches S only after a very long time.
func TestLargerSamplesFindMore(t *testing.T) {
	p := shares(150, 1)
	for n := 1; n <= 2000; n *= 2 {
		if a, b := expected(p, n), expected(p, 2*n); b < a+0.5 {
			t.Errorf("from %d to %d fossils the mean grows from %g to %g only", n, 2*n, a, b)
		}
	}
	if got := expected(p, 100000); math.Abs(got-150) > 0.001 {
		t.Errorf("after 100,000 fossils the mean is %g, want 150", got)
	}
}

// World A has 150 kinds and world B 60. The raw means, for 100 and 1,000 fossils,
// put B first. The means of equal samples put A first at each size from 2 on. In
// 500 pairs the raw counts are right in at most 1 percent, and equal samples of
// 100 in at least 97 percent.
func TestEqualSamplesGiveTheRightOrder(t *testing.T) {
	const pairs = 500
	a, b := shares(150, 1), shares(60, 1)
	if x, y := expected(a, 100), expected(b, 1000); x >= y {
		t.Errorf("the raw means are %g and %g: this world does not show the fault", x, y)
	}
	for n := 2; n <= 5000; n++ {
		if x, y := expected(a, n), expected(b, n); x <= y {
			t.Fatalf("%d fossils from each: means %g and %g", n, x, y)
		}
	}
	rng := source(20)
	raw, equal := 0, 0
	for range pairs {
		x, _ := draw(rng, a, 100)
		y, _ := draw(rng, b, 1000)
		if x[100] > y[1000] {
			raw++
		}
		if x[100] > y[100] {
			equal++
		}
	}
	t.Logf("right order in %d pairs: raw %d, equal %d", pairs, raw, equal)
	if raw > pairs/100 || equal < pairs*97/100 {
		t.Errorf("right order: raw %d, equal %d of %d", raw, equal, pairs)
	}
}

// Equal samples are no magic. When one kind takes most of the fossils of the
// richer world, equal samples put the poorer and more even world first.
func TestUnevenWorldCanFoolEqualSamples(t *testing.T) {
	if rich, poor := expected(shares(150, 2), 100), expected(shares(60, 0), 100); rich >= poor {
		t.Errorf("the uneven world shows %g kinds, the even one %g", rich, poor)
	}
}

func TestSteps(t *testing.T) {
	got := steps(1000, 100, 750)
	want := []int{0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 750, 1000}
	if len(got) != len(want) {
		t.Fatalf("steps %v, want %v", got, want)
	}
	for i := range got {
		if got[i] != want[i] {
			t.Fatalf("steps %v, want %v", got, want)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-repeats", "50", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"curve.csv": 13, "kinds.csv": 212, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
		if again, _ := os.ReadFile(filepath.Join(dirs[1], name)); string(again) != string(data) {
			t.Errorf("%s: two runs with one seed differ", name)
		}
	}
	for _, args := range [][]string{{"-kinds-a", "0"}, {"-fossils-b", "0"}, {"-uneven-a", "NaN"}, {"-repeats", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
