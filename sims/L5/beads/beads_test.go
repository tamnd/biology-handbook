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

// The mean of the Chapman estimate is a fraction with no rounding here. The
// test takes every jar of 1 to 30 beads with every number of marked beads and
// every second handful. When both together are at least N, the mean is exactly
// N. Otherwise it is below N, by the amount of the formula.
func TestExactMean(t *testing.T) {
	equal, below := 0, 0
	for n := 1; n <= 30; n++ {
		truth := big.NewRat(int64(n), 1)
		for m := 0; m <= n; m++ {
			for c := 0; c <= n; c++ {
				mean := chapmanMean(n, m, c)
				if m+c >= n {
					equal++
					if mean.Cmp(truth) != 0 {
						t.Fatalf("N = %d, M = %d, C = %d: the mean is %s and not N", n, m, c, mean.RatString())
					}
				} else {
					below++
					if mean.Cmp(truth) >= 0 {
						t.Fatalf("N = %d, M = %d, C = %d: the mean is %s and not below N", n, m, c, mean.RatString())
					}
				}
				if got := new(big.Rat).Sub(truth, mean); got.Cmp(shortfall(n, m, c)) != 0 {
					t.Fatalf("N = %d, M = %d, C = %d: below N by %s, the formula gives %s", n, m, c, got.RatString(), shortfall(n, m, c).RatString())
				}
			}
		}
	}
	t.Logf("%d jars with the mean N, %d jars with a mean below N", equal, below)
}

// The chances of all counts add up to exactly 1. For a jar of 6 beads with 3
// red ones, a handful of 2 has no red bead in 3 of 15 handfuls.
func TestChance(t *testing.T) {
	if got := chance(6, 3, 2, 0); got.Cmp(big.NewRat(3, 15)) != 0 {
		t.Errorf("the chance of no red bead is %s, want 1/5", got.RatString())
	}
	for _, x := range [][3]int{{200, 50, 50}, {200, 150, 100}, {7, 0, 3}, {7, 7, 3}} {
		sum := new(big.Rat)
		for r := 0; r <= x[2]; r++ {
			sum.Add(sum, chance(x[0], x[1], x[2], r))
		}
		if sum.Cmp(big.NewRat(1, 1)) != 0 {
			t.Errorf("%v: the chances add up to %s", x, sum.RatString())
		}
	}
}

// The second handful of the program follows the exact chances. With 40,000
// handfuls the mean estimate may be off by 4 exact standard errors. With a new
// seed, a correct program fails one comparison about once in 16,000 times.
func TestHandfuls(t *testing.T) {
	const runs, limit = 40000, 4
	for i, x := range [][3]int{{200, 50, 50}, {200, 20, 20}, {30, 15, 20}} {
		n, m, c := x[0], x[1], x[2]
		rng := source(uint64(i))
		var sum float64
		for range runs {
			sum += chapman(m, c, handful(rng, n, m, c))
		}
		want, _ := chapmanMean(n, m, c).Float64()
		se := spread(n, m, c) / math.Sqrt(runs)
		t.Logf("%v: mean %.3f, want %.3f, limit %.3f", x, sum/runs, want, limit*se)
		if math.Abs(sum/runs-want) > limit*se {
			t.Errorf("%v: mean estimate %g, want %g", x, sum/runs, want)
		}
	}
}

// The range that fits with a count holds the true number with a chance of at
// least 95 percent, for each true number from 50 to 600. The chance is a sum of
// exact terms, so only the rounding of the sum, below 1e-9, is allowed.
func TestRangeHoldsTheTruth(t *testing.T) {
	const m, c = 50, 50
	low, high := make([]int, c+1), make([]int, c+1)
	for r := range low {
		low[r], high[r] = fits(m, c, r)
	}
	least := 1.0
	for n := 50; n <= 600; n++ {
		held := 0.0
		for r := range low {
			if low[r] <= n && (high[r] == 0 || n <= high[r]) {
				few, _ := tails(n, m, c, r)
				before, _ := tails(n, m, c, r-1)
				held += few - before
			}
		}
		least = min(least, held)
	}
	t.Logf("the least chance is %.4f", least)
	if least < 0.95-1e-9 {
		t.Errorf("a range holds the truth with the chance %g only", least)
	}
}

// The ends of a range are the first and the last number that fit.
func TestRangeEnds(t *testing.T) {
	for _, r := range []int{1, 5, 12, 30, 50} {
		low, high := fits(50, 50, r)
		if few, _ := tails(low, 50, 50, r); few < 0.025 {
			t.Errorf("%d red: %d does not fit", r, low)
		}
		if _, many := tails(high, 50, 50, r); many < 0.025 {
			t.Errorf("%d red: %d does not fit", r, high)
		}
		if _, many := tails(high+1, 50, 50, r); many >= 0.025 {
			t.Errorf("%d red: %d fits too", r, high+1)
		}
		if low > 100-r {
			if few, _ := tails(low-1, 50, 50, r); few >= 0.025 {
				t.Errorf("%d red: %d fits too", r, low-1)
			}
		}
	}
}

// When a mark falls off with the chance q, the mean number of red beads is
// C M (1 - q)/N. The variance of one count is below C/4 + 1, so 20,000 counts
// give a standard error below 0.026.
func TestLostMarks(t *testing.T) {
	const n, m, c, q, runs = 200, 50, 50, 0.2, 20000
	rng := source(9)
	sum := 0
	for range runs {
		sum += handful(rng, n, keep(rng, m, q), c)
	}
	got, want := float64(sum)/runs, c*m*(1-q)/n
	if math.Abs(got-want) > 4*math.Sqrt((c/4.0+1)/runs) {
		t.Errorf("mean number of red beads %g, want %g", got, want)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-runs", "200", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"handfuls.csv": 22, "means.csv": 13, "ranges.csv": 53, "distribution.csv": 0, "summary.json": 0} {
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
	for _, args := range [][]string{{"-n", "0"}, {"-marked", "201"}, {"-lost", "2"}, {"-runs", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
