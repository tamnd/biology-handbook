package ssa

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// birthDeath makes a molecule with the constant rate k and loses each molecule
// with the rate g: the simplest model of the RNA copies of one gene.
func birthDeath(k, g float64) []Reaction {
	return []Reaction{
		{func([]int) float64 { return k }, []int{1}},
		{func(n []int) float64 { return g * float64(n[0]) }, []int{-1}},
	}
}

// counts runs the reactions many times and counts how often each number of the
// first molecule is there at the end.
func counts(rng *rand.Rand, n []int, r []Reaction, end float64, runs int) map[int]int {
	c := map[int]int{}
	for range runs {
		c[Run(rng, n, r, end, nil)[0]]++
	}
	return c
}

// check compares the mean and the variance of the counts with the exact
// chances p[0], p[1], ... The standard error of the variance uses the fourth
// moment of the exact distribution.
func check(t *testing.T, name string, c map[int]int, p []float64, runs int) {
	t.Helper()
	var mean, variance, fourth, gotMean, gotVar float64
	for n, q := range p {
		mean += float64(n) * q
	}
	for n, q := range p {
		d := float64(n) - mean
		variance += d * d * q
		fourth += d * d * d * d * q
	}
	for n, k := range c {
		gotMean += float64(n*k) / float64(runs)
	}
	for n, k := range c {
		d := float64(n) - gotMean
		gotVar += d * d * float64(k) / float64(runs-1)
	}
	if se := math.Sqrt(variance / float64(runs)); math.Abs(gotMean-mean) > limit*se {
		t.Errorf("%s: mean %g, want %g with standard error %g", name, gotMean, mean, se)
	}
	if se := math.Sqrt((fourth - variance*variance) / float64(runs)); math.Abs(gotVar-variance) > limit*se {
		t.Errorf("%s: variance %g, want %g with standard error %g", name, gotVar, variance, se)
	}
	// The shape of the distribution: each number with an expected count of 100
	// or more must be within the limit.
	for n, q := range p {
		if want := q * float64(runs); want >= 100 {
			if z := (float64(c[n]) - want) / math.Sqrt(want*(1-q)); math.Abs(z) > limit {
				t.Errorf("%s: n = %d came %d times, want %.0f (%.1f standard errors)", name, n, c[n], want, z)
			}
		}
	}
}

// From zero, birth and death has a Poisson distribution at each time t, with
// the mean k/g (1 - exp(-g t)).
func TestBirthDeathIsPoisson(t *testing.T) {
	const k, g, runs = 20.0, 2.0, 20000
	for _, end := range []float64{0.2, 4} {
		mean := k / g * (1 - math.Exp(-g*end))
		p := make([]float64, 80)
		p[0] = math.Exp(-mean)
		for n := 1; n < len(p); n++ {
			p[n] = p[n-1] * mean / float64(n)
		}
		check(t, "birth and death", counts(source(1), []int{0}, birthDeath(k, g), end, runs), p, runs)
	}
}

// Decay alone: each of 50 molecules is still there at the time t with the
// chance exp(-g t), so the number has a binomial distribution.
func TestDecayIsBinomial(t *testing.T) {
	const n0, g, end, runs = 50, 1.0, 0.7, 20000
	q := math.Exp(-g * end)
	p := make([]float64, n0+1)
	p[0] = math.Pow(1-q, n0)
	for n := 1; n <= n0; n++ {
		p[n] = p[n-1] * float64(n0-n+1) / float64(n) * q / (1 - q)
	}
	check(t, "decay", counts(source(2), []int{n0}, birthDeath(0, g), end, runs), p, runs)
}

// Binding, A + B to C and back. A + C and B + C never change. The chances of
// each number of A follow the master equation, one rate equation for the chance
// of each state, which package ode solves.
func TestBindingAgreesWithTheMasterEquation(t *testing.T) {
	const a0, b0, on, off, end, runs = 12, 8, 0.1, 0.5, 1.5, 20000
	binding := []Reaction{
		{func(n []int) float64 { return on * float64(n[0]*n[1]) }, []int{-1, -1, 1}},
		{func(n []int) float64 { return off * float64(n[2]) }, []int{1, 1, -1}},
	}
	// The state c is the number of pairs, from 0 to 8.
	master := func(_ float64, p []float64) []float64 {
		dp := make([]float64, len(p))
		for c := range p {
			if c < b0 {
				flow := on * float64((a0-c)*(b0-c)) * p[c]
				dp[c], dp[c+1] = dp[c]-flow, dp[c+1]+flow
			}
			if c > 0 {
				flow := off * float64(c) * p[c]
				dp[c], dp[c-1] = dp[c]-flow, dp[c-1]+flow
			}
		}
		return dp
	}
	start := make([]float64, b0+1)
	start[0] = 1
	points := ode.Solve(master, 0, start, end, 500)
	p := make([]float64, a0+1)
	for c, q := range points[len(points)-1].Y {
		p[a0-c] = q
	}
	check(t, "binding", counts(source(3), []int{a0, b0, 0}, binding, end, runs), p, runs)

	events, before := 0, -1.0
	Run(source(4), []int{a0, b0, 0}, binding, 50, func(at float64, n []int) {
		if n[0]+n[2] != a0 || n[1]+n[2] != b0 || at <= before {
			t.Fatalf("t = %g after %g: the numbers are %v", at, before, n)
		}
		events, before = events+1, at
	})
	if events < 100 {
		t.Errorf("only %d events", events)
	}
}

// Over 400 seeds the errors of the mean, counted in standard errors, have the
// mean 0 and the spread 1. The limits are 4 standard errors: 4/sqrt(400) and
// 4/sqrt(800).
func TestManySeeds(t *testing.T) {
	const seeds, runs, mean = 400, 100, 5.0
	var sum, squares float64
	for seed := range uint64(seeds) {
		total := 0
		for n, k := range counts(source(seed), []int{0}, birthDeath(5, 1), 12, runs) {
			total += n * k
		}
		z := (float64(total)/runs - mean) / math.Sqrt(mean/runs)
		sum += z
		squares += z * z
	}
	if m, s := sum/seeds, math.Sqrt(squares/seeds); math.Abs(m) > 0.2 || math.Abs(s-1) > 0.142 {
		t.Errorf("the errors have mean %.3f and spread %.3f, want 0 and 1", m, s)
	}
}

// With no molecule and no birth nothing can happen, and the run must end. The
// caller keeps its own numbers.
func TestRunEndsAndKeepsTheStart(t *testing.T) {
	n := []int{3}
	if got := Run(source(5), n, birthDeath(0, 1), math.Inf(1), nil); got[0] != 0 || n[0] != 3 {
		t.Errorf("end %v and start %v, want 0 and 3", got, n)
	}
}
