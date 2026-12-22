// Package wf is the model of Wright and Fisher: how the number of copies of an
// allele changes by chance from one generation to the next.
//
// A population has m copies of a gene (m = 2N for N diploid organisms). Each
// copy of the next generation picks its parent at random from this generation.
// So the number of copies of the allele A drifts, until A is lost (0 copies) or
// fixed (m copies).
//
// With selection, a copy of A is picked 1+s times as often as another copy. The
// model leaves out mutation, migration, sex and overlap of generations, and m
// stays the same. The caller makes the source of random numbers, with a fixed
// seed.
package wf

import (
	"math"
	"math/rand/v2"
)

// Chance is the chance that one copy of the next generation is A, when k of the
// m copies are A now and the advantage of A is s.
func Chance(m, k int, s float64) float64 {
	p := float64(k) / float64(m)
	return p * (1 + s) / (1 + p*s)
}

// Next returns the number of copies of A in the next generation: m draws, each
// of them A with the same chance.
func Next(rng *rand.Rand, m, k int, s float64) int {
	chance := Chance(m, k, s)
	next := 0
	for range m {
		if rng.Float64() < chance {
			next++
		}
	}
	return next
}

// Fate follows A from k copies until it is lost or fixed. It says whether A was
// fixed, and after how many generations the end came.
func Fate(rng *rand.Rand, m, k int, s float64) (fixed bool, generations int) {
	for 0 < k && k < m {
		k = Next(rng, m, k, s)
		generations++
	}
	return k == m, generations
}

// Kimura is the chance that A is fixed from the frequency p, by the formula of
// Kimura (1962), (1 - exp(-2msp)) / (1 - exp(-2ms)). It takes the frequency as a
// smooth quantity, so it is good for many copies and a small s. With no
// selection the chance is p, and that is exact.
func Kimura(m int, p, s float64) float64 {
	if s == 0 {
		return p
	}
	a := -2 * float64(m) * s
	return math.Expm1(a*p) / math.Expm1(a)
}
