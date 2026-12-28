package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run. The
// limit is 4 standard errors: with a new seed, a correct program fails one
// comparison with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// A neutral variant that starts at a share of 0.2 is fixed in 20 percent of the
// runs. The test makes 20,000 runs for each population. The standard error of a
// share p is sqrt(p(1-p)/runs) = 0.0028, so the result may be off by 0.0113.
func TestFixedInTwentyPercent(t *testing.T) {
	const runs, p = 20000, 0.2
	se := math.Sqrt(p * (1 - p) / runs)
	for _, n := range []int{10, 20, 50} {
		got := fixedShare(source(uint64(n)), n, n/5, runs)
		t.Logf("%d copies: fixed in %.4f of %d runs, want %.4f, limit %.4f", n, got, runs, p, limit*se)
		if math.Abs(got-p) > limit*se {
			t.Errorf("%d copies: fixed in %g, want %g with standard error %g", n, got, p, se)
		}
	}
}

// The chance that two copies differ is multiplied by 1 - 1/n in one generation.
// For each number of copies k the test makes 40,000 draws of one generation. The
// standard error comes from the spread of the draws; the largest is
// below 0.0007, so the result may be off by at most 0.0028.
func TestVarietyFallsInOneGeneration(t *testing.T) {
	const n, runs = 20, 40000
	rng := source(1)
	largest := 0.0
	for k := 1; k < n; k++ {
		e := meanVariety(rng, n, k, 1, runs)[1]
		want := variety(n, k) * (1 - 1.0/n)
		if math.Abs(e.mean-want) > limit*e.se {
			t.Errorf("k = %d: variety %g after one generation, want %g with standard error %g", k, e.mean, want, e.se)
		}
		largest = math.Max(largest, e.se)
	}
	t.Logf("the largest standard error is %.5f", largest)
	if largest > 0.0007 {
		t.Errorf("the largest standard error is %g, more than 0.0007", largest)
	}
}

// The fall goes on at the same rate in each of 40 generations. The test makes
// 20,000 runs, and the standard error of each mean comes from the runs.
func TestVarietyFallsInEachGeneration(t *testing.T) {
	const generations, runs = 40, 20000
	for _, n := range []int{10, 50} {
		worst := 0.0
		for g, e := range meanVariety(source(uint64(n)), n, n/5, generations, runs) {
			want := expectedVariety(n, n/5, g)
			if g == 0 {
				if e.mean-want > 1e-12 || want-e.mean > 1e-12 {
					t.Errorf("n = %d: variety %g at the start, want %g", n, e.mean, want)
				}
				continue
			}
			z := math.Abs(e.mean-want) / e.se
			worst = math.Max(worst, z)
			if z > limit {
				t.Errorf("n = %d, generation %d: variety %g, want %g with standard error %g", n, g, e.mean, want, e.se)
			}
		}
		t.Logf("%d copies: the largest error in %d generations is %.2f standard errors", n, generations, worst)
	}
}

// A small population drifts faster. After 20 generations the spread of the
// share is sqrt(p(1-p)(1-(1-1/n)^20)): 0.32 for 20 copies and 0.056 for 1,000.
// With 2,000 runs the error of a spread is about 2 percent, and more for a
// share with two ends, so the test permits 10 percent.
func TestSmallPopulationsSpreadMore(t *testing.T) {
	const runs, generations = 2000, 20
	for _, n := range []int{20, 1000} {
		rng := source(uint64(n))
		var squares float64
		for range runs {
			d := float64(path(rng, n, n/5, generations)[generations])/float64(n) - 0.2
			squares += d * d
		}
		got := math.Sqrt(squares / runs)
		want := math.Sqrt(0.16 * (1 - math.Pow(1-1/float64(n), generations)))
		if math.Abs(got/want-1) > 0.1 {
			t.Errorf("%d copies: the spread after %d generations is %g, want %g", n, generations, got, want)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-runs", "100", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"paths.csv": 103, "variety.csv": 63, "summary.json": 0} {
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
}

func TestBadFlags(t *testing.T) {
	var b strings.Builder
	for _, args := range [][]string{{"-small", "1"}, {"-start", "1.2"}, {"-start", "NaN"}, {"-paths", "0"}, {"-runs", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
