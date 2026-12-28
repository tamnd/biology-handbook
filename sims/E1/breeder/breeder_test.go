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

// The mean response is h2 times the selection differential. The test makes
// 2,000 runs of 500 animals for each case. The standard error is that of the
// mean of R - h2 S over the runs, and it comes from their spread. It is at most
// 0.002 standard deviations of the trait, so the result may be off by at most
// 0.008, where the response is up to 1.4.
func TestBreedersEquation(t *testing.T) {
	const animals, runs = 500, 2000
	rng := source(1)
	for _, keep := range []float64{0.2, 0.5} {
		for _, h2 := range []float64{0, 0.25, 0.5, 0.8, 1} {
			e := repeat(rng, animals, keep, h2, runs)
			t.Logf("h2 = %g, keep %g: S = %.4f, R = %.4f, h2 S = %.4f, limit %.4f", h2, keep, e.s, e.r, h2*e.s, limit*e.se)
			if e.se > 0.002 {
				t.Errorf("h2 = %g, keep %g: the standard error is %g, more than 0.002", h2, keep, e.se)
			}
			if math.Abs(e.r-h2*e.s) > limit*e.se {
				t.Errorf("h2 = %g, keep %g: response %g, want %g with standard error %g", h2, keep, e.r, h2*e.s, e.se)
			}
		}
	}
}

// For a normal trait and many animals, S is the height of the normal curve at
// the cut, over the share that is kept: 1.400 for 20 percent. With 20,000
// animals and 50 runs the standard error of the mean of S is about 0.001, so the
// limit is 0.005.
func TestSelectionDifferential(t *testing.T) {
	const keep = 0.2
	cut := math.Sqrt2 * math.Erfinv(1-2*keep)
	want := math.Exp(-cut*cut/2) / math.Sqrt(2*math.Pi) / keep
	if got := repeat(source(2), 20000, keep, 0.5, 50).s; math.Abs(got-want) > 0.005 {
		t.Errorf("S = %g, want %g", got, want)
	}
}

// With no selection the slope of the young on the mean of the parents is h2.
// The test makes 40,000 families for each h2. The standard error of the slope is
// at most sqrt(1/(40000 * 0.5)) = 0.0071, so the result may be off by 0.028.
func TestSlopeIsTheHeritability(t *testing.T) {
	rng := source(3)
	for _, h2 := range []float64{0, 0.3, 0.7, 1} {
		xs, ys := familyValues(rng, 40000, h2)
		got, se := regression(xs, ys)
		if math.Abs(got-h2) > limit*se {
			t.Errorf("the slope is %g, want %g with standard error %g", got, h2, se)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-runs", "20", "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"animals.csv": 502, "families.csv": 302, "response.csv": 13} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	if _, err := os.Stat(filepath.Join(dir, "summary.json")); err != nil {
		t.Error(err)
	}
}

func TestBadFlags(t *testing.T) {
	var b strings.Builder
	for _, args := range [][]string{{"-h2", "1.1"}, {"-h2", "NaN"}, {"-keep", "0"}, {"-keep", "0.001"}, {"-runs", "1"}, {"-animals", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
