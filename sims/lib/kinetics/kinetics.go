// Package kinetics holds the rates of the simplest models of Volume F5: growth
// to a limit, the rate of an enzyme, a Hill curve, and birth and death by
// chance. The rates go into package ode, which solves equations, and the
// reactions go into package ssa, which plays them one event at a time.
//
// All numbers come from the caller, in units that agree with each other. A
// function that needs chance takes the source of random numbers from the
// caller, with a fixed seed.
package kinetics

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/biology-handbook/sims/lib/ssa"
)

// Logistic is the rate of change r n (1 - n/k) of a population n that grows at
// the rate r for each head when it is small, and stops at the limit k.
func Logistic(n, r, k float64) float64 { return r * n * (1 - n/k) }

// LogisticAt is the exact solution of dn/dt = Logistic(n, r, k) at the time t,
// from n0 at the time 0. It holds for n0 from 0 up, also above k.
func LogisticAt(t, n0, r, k float64) float64 {
	if n0 == 0 {
		return 0
	}
	return k / (1 + (k-n0)/n0*math.Exp(-r*t))
}

// MichaelisMenten is the rate vmax s/(km + s) of an enzyme with the free
// substrate s. At s = km it is half of vmax.
func MichaelisMenten(s, vmax, km float64) float64 { return vmax * s / (km + s) }

// Hill is the curve top x^n/(half^n + x^n) for a dose x from 0 up. At x = half
// it is half of top, for each exponent n above 0. With n = 1 it is the curve of
// Michaelis and Menten.
func Hill(x, top, half, n float64) float64 {
	if x == 0 {
		return 0
	}
	return top / (1 + math.Pow(half/x, n))
}

// MakeAndLose is a molecule that is made at the constant rate k, and of which
// each one is lost at the rate g. At rest its number has a Poisson
// distribution with the mean k/g.
func MakeAndLose(k, g float64) []ssa.Reaction {
	return []ssa.Reaction{
		{Rate: func([]int) float64 { return k }, Change: []int{1}},
		{Rate: func(n []int) float64 { return g * float64(n[0]) }, Change: []int{-1}},
	}
}

// BirthsAndDeaths is a population in which each one divides or has young at the
// rate b, and dies at the rate d. A population of zero stays at zero.
func BirthsAndDeaths(b, d float64) []ssa.Reaction {
	return []ssa.Reaction{
		{Rate: func(n []int) float64 { return b * float64(n[0]) }, Change: []int{1}},
		{Rate: func(n []int) float64 { return d * float64(n[0]) }, Change: []int{-1}},
	}
}

// BirthsAndDeathsAt gives the exact mean and variance of BirthsAndDeaths at the
// time t, from n0 at the time 0. The mean depends only on b - d. The variance
// also depends on b + d.
func BirthsAndDeathsAt(t float64, n0 int, b, d float64) (mean, variance float64) {
	r := b - d
	grow := math.Exp(r * t)
	each := t // the limit of (exp(rt) - 1)/r at r = 0
	if r != 0 {
		each = math.Expm1(r*t) / r
	}
	return float64(n0) * grow, float64(n0) * (b + d) * grow * each
}

// Watch runs the reactions once with package ssa, from the numbers n at the
// time 0, and gives the numbers at each of the times. The times must go up and
// must not be below 0.
func Watch(rng *rand.Rand, n []int, reactions []ssa.Reaction, times []float64) [][]int {
	if len(times) == 0 {
		return nil
	}
	seen := make([][]int, 0, len(times))
	last := append([]int(nil), n...)
	// before notes the last numbers for each time that lies before t.
	before := func(t float64) {
		for len(seen) < len(times) && times[len(seen)] < t {
			seen = append(seen, append([]int(nil), last...))
		}
	}
	ssa.Run(rng, n, reactions, times[len(times)-1], func(t float64, now []int) {
		before(t)
		copy(last, now)
	})
	before(math.Inf(1))
	return seen
}
