package main

import (
	"math"
	"math/rand/v2"
	"testing"
)

// With 2 copies the chance to become one is 1/2 in each generation:
// 2 generations on average. One copy needs none.
func TestSmall(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 1))
	if generations(1, rng) != 0 {
		t.Error("one copy is one already")
	}
	sum := 0
	for range 40000 {
		sum += generations(2, rng)
	}
	if got := float64(sum) / 40000; math.Abs(got-2) > 0.05 {
		t.Errorf("got %.3f, want 2", got)
	}
}
