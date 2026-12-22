package wf

import (
	"math"
	"math/rand/v2"
	"testing"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// fixedShare is the share of the runs in which A is fixed.
func fixedShare(rng *rand.Rand, m, k int, s float64, runs int) float64 {
	n := 0
	for range runs {
		if fixed, _ := Fate(rng, m, k, s); fixed {
			n++
		}
	}
	return float64(n) / float64(runs)
}

// exactFixation finds the chance of fixation from each number of copies with no
// random numbers. The chance u from k copies is the mean of u over the next
// generation. The function starts with u = k/m and takes this mean again and
// again, until u does not change.
func exactFixation(m int, s float64) []float64 {
	row := make([][]float64, m+1) // row[k][j] is the chance to go from k to j
	for k := range row {
		row[k] = binomial(m, Chance(m, k, s))
	}
	u := make([]float64, m+1)
	for k := range u {
		u[k] = float64(k) / float64(m)
	}
	for change := 1.0; change > 1e-13; {
		change = 0
		next := make([]float64, m+1)
		for k := range u {
			for j, q := range row[k] {
				next[k] += q * u[j]
			}
			change = math.Max(change, math.Abs(next[k]-u[k]))
		}
		u = next
	}
	return u
}

// binomial is the chance of 0, 1, ..., m successes in m draws.
func binomial(m int, p float64) []float64 {
	q := make([]float64, m+1)
	if p == 0 || p == 1 {
		q[int(p)*m] = 1
		return q
	}
	all, _ := math.Lgamma(float64(m + 1))
	for j := range q {
		a, _ := math.Lgamma(float64(j + 1))
		b, _ := math.Lgamma(float64(m - j + 1))
		q[j] = math.Exp(all - a - b + float64(j)*math.Log(p) + float64(m-j)*math.Log1p(-p))
	}
	return q
}

// With no selection the chance of fixation is the frequency at the start. This
// is exact for each m.
func TestNeutralFixationIsTheFrequency(t *testing.T) {
	const m, runs = 40, 10000
	rng := source(1)
	for _, k := range []int{1, 8, 20, 34} {
		p := float64(k) / m
		got := fixedShare(rng, m, k, 0, runs)
		if se := math.Sqrt(p * (1 - p) / runs); math.Abs(got-p) > limit*se {
			t.Errorf("%d of %d copies: fixed in %g, want %g with standard error %g", k, m, got, p, se)
		}
	}
}

// Selection, against the exact chance of the same model.
func TestSelectionAgainstTheExactChance(t *testing.T) {
	const m, runs = 60, 10000
	rng := source(2)
	for _, s := range []float64{-0.02, 0.02, 0.1} {
		exact := exactFixation(m, s)
		for _, k := range []int{1, 15} {
			p := exact[k]
			got := fixedShare(rng, m, k, s, runs)
			if se := math.Sqrt(p * (1 - p) / runs); math.Abs(got-p) > limit*se {
				t.Errorf("s = %g, k = %d: fixed in %g, want %g with standard error %g", s, k, got, p, se)
			}
		}
	}
}

// The formula of Kimura against the exact chance: within 3 per cent for 200
// copies and s up to 0.02. There is no chance in this test.
func TestKimuraIsClose(t *testing.T) {
	const m = 200
	for _, s := range []float64{-0.005, 0, 0.005, 0.02} {
		exact := exactFixation(m, s)
		for _, k := range []int{1, 20, 100} {
			got := Kimura(m, float64(k)/m, s)
			if r := got/exact[k] - 1; math.Abs(r) > 0.03 {
				t.Errorf("s = %g, k = %d: Kimura %g, exact %g, off by %.1f per cent", s, k, got, exact[k], 100*r)
			}
		}
	}
}

// Drift uses up variety: the mean of 2p(1-p) falls by the factor 1 - 1/m in each
// generation, and the mean of p stays the same.
func TestDriftOfTheMean(t *testing.T) {
	const m, k0, generations, runs = 50, 20, 30, 20000
	rng := source(3)
	var p, h, pp, hh float64
	for range runs {
		k := k0
		for range generations {
			k = Next(rng, m, k, 0)
		}
		x := float64(k) / m
		y := 2 * x * (1 - x)
		p, h, pp, hh = p+x/runs, h+y/runs, pp+x*x/runs, hh+y*y/runs
	}
	if se := math.Sqrt((pp - p*p) / runs); math.Abs(p-0.4) > limit*se {
		t.Errorf("mean frequency %g, want 0.4 with standard error %g", p, se)
	}
	want := 0.48 * math.Pow(1-1.0/m, generations)
	if se := math.Sqrt((hh - h*h) / runs); math.Abs(h-want) > limit*se {
		t.Errorf("mean of 2p(1-p) is %g, want %g with standard error %g", h, want, se)
	}
}

// Over 400 seeds the errors of the share, counted in standard errors, have the
// mean 0 and the spread 1. The limits are 4 standard errors: 4/sqrt(400) and
// 4/sqrt(800).
func TestManySeeds(t *testing.T) {
	const seeds, runs, m, k = 400, 100, 20, 6
	var sum, squares float64
	for seed := range uint64(seeds) {
		z := (fixedShare(source(seed), m, k, 0, runs) - 0.3) / math.Sqrt(0.3*0.7/runs)
		sum += z
		squares += z * z
	}
	if mean, spread := sum/seeds, math.Sqrt(squares/seeds); math.Abs(mean) > 0.2 || math.Abs(spread-1) > 0.142 {
		t.Errorf("the errors have mean %.3f and spread %.3f, want 0 and 1", mean, spread)
	}
}

// Lost is lost and fixed is fixed: without mutation the two ends stay.
func TestEndsStay(t *testing.T) {
	rng := source(4)
	if Next(rng, 30, 0, 0.5) != 0 || Next(rng, 30, 30, -0.5) != 30 {
		t.Error("an allele came back, or a fixed one was lost")
	}
	if fixed, g := Fate(rng, 30, 30, 0); !fixed || g != 0 {
		t.Errorf("a fixed allele: fixed %v after %d generations, want true after 0", fixed, g)
	}
}
