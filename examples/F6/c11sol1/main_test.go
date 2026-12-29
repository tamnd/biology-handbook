package main

import (
	"math/rand/v2"
	"slices"
	"testing"
)

func TestMixedPots(t *testing.T) {
	dice := rand.New(rand.NewPCG(1, 1))
	first := 0
	for range 8000 {
		pots := mixedPots(dice, 8)
		if slices.Contains(pots[:4], 1) {
			first++
		}
		slices.Sort(pots)
		if !slices.Equal(pots, []int{1, 2, 3, 4, 5, 6, 7, 8}) {
			t.Fatalf("not the pots 1 to 8: %v", pots)
		}
	}
	// Pot 1 gets light in half of the plans: 4,000 expected, the
	// standard deviation is 44.7, and four of them are 179.
	if first < 4000-179 || first > 4000+179 {
		t.Errorf("pot 1 got light %d times of 8000", first)
	}
}
