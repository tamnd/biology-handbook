package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The limits are 4.5 standard errors. With a new seed, one check goes wrong by
// chance about 7 times in a million, and all checks of this file together less
// than once in a thousand.
const limit = 4.5

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 7)) }

// near compares the mean and the variance of the counts with known values. The
// fourth moment of the counts gives the standard error of the variance.
func near(t *testing.T, name string, xs []int64, mean, variance float64) {
	t.Helper()
	s := describe(xs)
	n, fourth := float64(len(xs)), 0.0
	for _, x := range xs {
		fourth += math.Pow(float64(x)-s.mean, 4) / n
	}
	if e := math.Sqrt(variance / n); math.Abs(s.mean-mean) > limit*e {
		t.Errorf("%s: mean %g, want %g with a standard error of %.2g", name, s.mean, mean, e)
	}
	if e := math.Sqrt((fourth - s.variance*s.variance) / n); math.Abs(s.variance-variance) > limit*e {
		t.Errorf("%s: variance %g, want %g with a standard error of %.2g", name, s.variance, variance, e)
	}
}

// The check of the chapter: the variance of the counts is equal to the mean.
// A mean of 100 has a standard deviation of 10. Four seeds with 20,000 plates
// from each of three tubes.
func TestVarianceEqualsMean(t *testing.T) {
	for seed := range uint64(4) {
		counts := repeat(source(seed), 20000, 1e8, 5, 0)
		for i, want := range []float64{1000, 100, 10} {
			near(t, "mean "+num(want), counts[i], want, want)
		}
		if sd := math.Sqrt(describe(counts[1]).variance); math.Abs(sd-10) > 0.25 {
			t.Errorf("seed %d: a mean of 100 has the standard deviation %g, want 10", seed, sd)
		}
	}
}

// Not only the spread but each count comes as often as Poisson says. The sum
// of the squares over 41 counts and the rest has 41 degrees of freedom.
func TestPoisson(t *testing.T) {
	const n = 50000
	xs := repeat(source(11), n, 1e8, 5, 0)[1]
	seen := map[int64]float64{}
	for _, x := range xs {
		seen[x]++
	}
	sum, restSeen, restWant := 0.0, float64(n), float64(n)
	for k := int64(80); k <= 120; k++ {
		want := n * poisson(k, 100)
		sum += (seen[k] - want) * (seen[k] - want) / want
		restSeen -= seen[k]
		restWant -= want
	}
	sum += (restSeen - restWant) * (restSeen - restWant) / restWant
	if most := 41 + limit*math.Sqrt(2*41); sum > most {
		t.Errorf("chi squared is %g, want at most %g", sum, most)
	}
}

// A mean of 3 leaves e^-3 = 5.0 percent of the plates empty.
func TestEmptyPlates(t *testing.T) {
	const n = 100000
	xs := repeat(source(12), n, 3e6, 5, 0)[1]
	want := math.Exp(-3)
	if got := shareIn(xs, 0, 0); math.Abs(got-want) > limit*math.Sqrt(want*(1-want)/n) {
		t.Errorf("%g of the plates are empty, want %g", got, want)
	}
}

// An unsteady hand adds to the variance: with an error of s in each of 6 steps
// it is m + m^2 ((1 + s^2)^6 - 1).
func TestUnsteadyHand(t *testing.T) {
	for _, off := range []float64{0.03, 0.1} {
		xs := repeat(source(13), 50000, 1e8, 5, off)[1]
		near(t, "pipette "+num(off), xs, 100, expectedVariance(1e8, 5, off))
	}
	if got := expectedVariance(1e8, 5, 0); math.Abs(got-100) > 1e-9 {
		t.Errorf("with a steady hand the variance should be 100, not %g", got)
	}
}

// The draw must be right for few cells and for a billion.
func TestBinomial(t *testing.T) {
	for _, c := range []struct {
		n int64
		p float64
	}{{5, 0.3}, {21, 0.1}, {100, 0.5}, {1000, 0.01}, {1e4, 0.9}, {1e9, 0.1}} {
		rng := source(uint64(c.n))
		xs := make([]int64, 40000)
		for i := range xs {
			if xs[i] = binomial(rng, c.n, c.p); xs[i] < 0 || xs[i] > c.n {
				t.Fatalf("%d successes in %d trials", xs[i], c.n)
			}
		}
		mean := float64(c.n) * c.p
		near(t, num(float64(c.n))+" trials", xs, mean, mean*(1-c.p))
	}
	if binomial(source(1), 1e9, 0) != 0 || binomial(source(1), 1e9, 1) != 1e9 {
		t.Error("a chance of 0 must move no cell, and a chance of 1 all cells")
	}
}

// No cell gets lost or made at a pipette step.
func TestCellsAreKept(t *testing.T) {
	flask := tube{1e9, full}
	moved := flask.take(source(3), passed)
	if flask.cells+moved != 1e9 || flask.ml != 9 {
		t.Errorf("%d cells stay in %g mL and %d go, want 1000000000 together and 9 mL", flask.cells, flask.ml, moved)
	}
}

func TestOutput(t *testing.T) {
	var a, b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir, "-plates", "200"}, &a); err != nil {
		t.Fatal(err)
	}
	table, err := os.ReadFile(filepath.Join(dir, "plates.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.Count(string(table), "\n"); got != 102 {
		t.Errorf("plates.csv has %d lines, want 102", got)
	}
	for _, w := range []*strings.Builder{&a, &b} {
		if err := run([]string{"-plates", "200", "-seed", "5"}, w); err != nil {
			t.Fatal(err)
		}
	}
	if a.String() != b.String() {
		t.Error("two runs with one seed give two results")
	}
	for _, args := range [][]string{{"-sample", "0"}, {"-tubes", "1"}, {"-plates", "5"}, {"-pipette", "50"}, {"-pipette", "NaN"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
	if err := run([]string{"-sample", "1", "-plates", "100"}, &b); err != nil {
		t.Errorf("a flask with almost no cells: %v", err)
	}
}
