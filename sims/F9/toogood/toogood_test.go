package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run.
func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// Mendel's seven crosses of 1866, dominant and recessive form. Their X2 add up
// to 2.14, the number of the flag -sum.
func TestMendelsSevenCrosses(t *testing.T) {
	want := []float64{0.263, 0.015, 0.391, 0.064, 0.451, 0.350, 0.607}
	sum := 0.0
	for i, c := range [][]int{{5474, 1850}, {6022, 2001}, {705, 224}, {882, 299}, {428, 152}, {651, 207}, {787, 277}} {
		x := fit(c, []int{3, 1})
		if math.Abs(x-want[i]) > 0.0005 {
			t.Errorf("%v: X2 is %.4f, want %g", c, x, want[i])
		}
		sum += x
	}
	if math.Abs(sum-2.14) > 0.005 {
		t.Errorf("the sum is %.4f, want 2.14", sum)
	}
}

// For a fixed number of seeds the mean of X2 is k - 1 exactly. The test goes
// through every possible sequence of up to 6 seeds, with its chance.
func TestTheMeanIsExact(t *testing.T) {
	for _, parts := range [][]int{{3, 1}, {1, 1}, {1, 2, 1}, {9, 3, 3, 1}} {
		whole := 0
		for _, p := range parts {
			whole += p
		}
		for n := 1; n <= 6; n++ {
			counts := make([]int, len(parts))
			var walk func(left int, chance float64) float64
			walk = func(left int, chance float64) float64 {
				if left == 0 {
					return chance * fit(counts, parts)
				}
				mean := 0.0
				for i, p := range parts {
					counts[i]++
					mean += walk(left-1, chance*float64(p)/float64(whole))
					counts[i]--
				}
				return mean
			}
			if got, want := walk(n, 1), float64(len(parts)-1); math.Abs(got-want) > 1e-12 {
				t.Errorf("ratio %v, %d seeds: the mean is %.15g, want %g", parts, n, got, want)
			}
		}
	}
}

// binomial is the chance of each number of seeds of the first class.
func binomial(n int, p float64) []float64 {
	b := []float64{1}
	for range n {
		next := make([]float64, len(b)+1)
		for i, q := range b {
			next[i] += q * (1 - p)
			next[i+1] += q * p
		}
		b = next
	}
	return b
}

// exactStopping adds up all cases of the gardener who stops, for the ratio 3:1:
// the mean of X2, its variance and the mean number of seeds.
func exactStopping(sowing, most int, stop float64) (mean, variance, seeds float64) {
	one := binomial(sowing, 0.75)
	going := []float64{1} // the chance to be still counting, with so many of the first class
	square := 0.0
	for s := 1; s <= most; s++ {
		next := make([]float64, len(going)+sowing)
		for i, q := range going {
			for j, r := range one {
				next[i+j] += q * r
			}
		}
		for i, q := range next {
			x := fit([]int{i, s*sowing - i}, []int{3, 1})
			if s == most || x <= stop {
				mean += q * x
				square += q * x * x
				seeds += q * float64(s*sowing)
				next[i] = 0
			}
		}
		going = next
	}
	return mean, square - mean*mean, seeds
}

// In the runs the mean of X2 is k - 1 for the fixed number of seeds, and it is
// the exact smaller value for the gardener who stops. Each mean may be off by 4
// standard errors: with a new seed a correct program fails one comparison about
// once in 16,000 times. The variance of X2 with a fixed number n of seeds is
// 2(k - 1) + (sum of 1/p - k*k - 2k + 2)/n.
func TestTheMeans(t *testing.T) {
	const gardens, crosses = 4000, 5
	const tables = gardens * crosses
	for _, parts := range [][]int{{3, 1}, {1, 2, 1}, {9, 3, 3, 1}} {
		k, whole, inverse := float64(len(parts)), 0, 0.0
		for _, p := range parts {
			whole += p
		}
		for _, p := range parts {
			inverse += float64(whole) / float64(p)
		}
		variance := 2*(k-1) + (inverse-k*k-2*k+2)/200
		got := grow(source(1), parts, 40, 5, -1, crosses, gardens).meanFit()
		if limit := 4 * math.Sqrt(variance/tables); math.Abs(got-(k-1)) > limit {
			t.Errorf("ratio %v: the mean is %.4f, want %g within %.4f", parts, got, k-1, limit)
		}
	}
	for _, stop := range []float64{0.05, 0.2, 1} {
		mean, variance, seeds := exactStopping(40, 5, stop)
		c := grow(source(2), []int{3, 1}, 40, 5, stop, crosses, gardens)
		t.Logf("stop at %g: mean %.4f, exact %.4f; seeds %.1f, exact %.1f", stop, c.meanFit(), mean, c.meanSeeds(), seeds)
		if limit := 4 * math.Sqrt(variance/tables); math.Abs(c.meanFit()-mean) > limit {
			t.Errorf("stop at %g: the mean is %.4f, want %.4f within %.4f", stop, c.meanFit(), mean, limit)
		}
		if mean >= 1 {
			t.Errorf("stop at %g: the exact mean is %g, want less than 1", stop, mean)
		}
	}
	// One sowing leaves nothing to choose, so the two kinds are the same.
	if mean, _, _ := exactStopping(200, 1, 0.2); math.Abs(mean-1) > 1e-9 {
		t.Errorf("with one sowing the mean is %g, want 1", mean)
	}
}

// How often does an honest gardener reach the sum 2.14 with seven crosses of
// 200 seeds? With d seeds too many or too few, X2 is d*d/37.5. So the sum of
// the squares must be at most 80, and the test adds up all cases.
func TestTheSmallSum(t *testing.T) {
	const gardens, most = 10000, 80 // 80/37.5 = 2.133 and 81/37.5 = 2.16
	one := make([]float64, most+1)
	for i, q := range binomial(200, 0.75) {
		if d := (i - 150) * (i - 150); d <= most {
			one[d] += q
		}
	}
	all := make([]float64, most+1)
	all[0] = 1
	for range 7 {
		next := make([]float64, most+1)
		for i, q := range all {
			for j := 0; i+j <= most; j++ {
				next[i+j] += q * one[j]
			}
		}
		all = next
	}
	want := 0.0
	for _, q := range all {
		want += q
	}
	got := grow(source(3), []int{3, 1}, 40, 5, -1, 7, gardens).atMost(2.14)
	limit := 4 * math.Sqrt(want*(1-want)/gardens)
	t.Logf("a sum of 2.14 or less: %.4f, exact %.4f", got, want)
	if math.Abs(got-want) > limit {
		t.Errorf("a share of %.4f has the sum 2.14 or less, want %.4f within %.4f", got, want, limit)
	}
}

// The gardener who stops does not bend the ratio over all her seeds: the seeds
// of the first class are three quarters. The limit is 4 standard errors for
// about 3 million seeds.
func TestTheRatioStaysRight(t *testing.T) {
	c := grow(source(4), []int{3, 1}, 40, 5, 0.2, 5, 5000)
	if limit := 4 * math.Sqrt(0.75*0.25/float64(c.seeds)); math.Abs(c.share()-0.75) > limit {
		t.Errorf("the share is %.5f, want 0.75 within %.5f", c.share(), limit)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-gardens", "200", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"sums.csv": 0, "sowings.csv": 7, "result.txt": 0, "summary.json": 0} {
		one, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		two, _ := os.ReadFile(filepath.Join(dirs[1], name))
		if string(one) != string(two) {
			t.Errorf("%s: two runs with one seed differ", name)
		}
		if got := strings.Count(string(one), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-ratio", "3"}, {"-ratio", "3:0"}, {"-ratio", "3:x"}, {"-sowing", "0"}, {"-most", "0"}, {"-stop", "-1"}, {"-crosses", "0"}, {"-gardens", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
