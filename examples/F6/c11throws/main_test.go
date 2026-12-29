package main

import (
	"math/rand/v2"
	"testing"
)

// Each face comes up in 1,000 throws, and no other number does.
func TestFaces(t *testing.T) {
	dice := rand.New(rand.NewPCG(11, 1))
	seen := map[int]bool{}
	for range 1000 {
		seen[dice.IntN(6)+1] = true
	}
	for face := 1; face <= 6; face++ {
		if !seen[face] {
			t.Errorf("no throw gave %d", face)
		}
	}
	if len(seen) != 6 {
		t.Errorf("%d different numbers, want 6", len(seen))
	}
}
