package main

import (
	"math/rand/v2"
	"testing"
)

// The fault: the mean never moves, so there is no spread to measure.
func TestMeanNeverMoves(t *testing.T) {
	xs := []float64{1, 2, 3, 6}
	dice := rand.New(rand.NewPCG(1, 1))
	for range 1000 {
		if got, err := mean(reshuffle(dice, xs)); err != nil || got != 3 {
			t.Fatalf("mean = %g, %v; want 3 each time", got, err)
		}
	}
}
