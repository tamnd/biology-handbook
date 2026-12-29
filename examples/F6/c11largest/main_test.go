package main

import (
	"math/rand/v2"
	"slices"
	"testing"
)

// The largest value is missing from a resample of four with the
// chance (3/4)^4 = 0.316.
func TestLargestIsOftenTheSame(t *testing.T) {
	xs := []float64{1, 2, 3, 6}
	dice := rand.New(rand.NewPCG(1, 1))
	same := 0
	for range 10000 {
		top := slices.Max(resample(dice, xs))
		if top > 6 {
			t.Fatalf("%g is larger than all values of the sample", top)
		}
		if top == 6 {
			same++
		}
	}
	// 6,836 expected; the standard deviation is 46.5, and four of
	// them are 186.
	if same < 6836-186 || same > 6836+186 {
		t.Errorf("the same in %d of 10000, want about 6836", same)
	}
}
