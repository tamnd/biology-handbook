package main

import (
	"math/rand/v2"
	"testing"
)

// Four standard deviations leave about 1 seed in 17,000 outside.
// region test
func TestWrinkled(t *testing.T) {
	const seed, peas = 1, 8000
	dice := rand.New(rand.NewPCG(seed, 1))
	n := wrinkled(dice, peas)
	// 2,000 expected. Four standard deviations are 155.
	if n < 2000-155 || n > 2000+155 {
		t.Errorf("seed %d: %d wrinkled, want 1845 to 2155", seed, n)
	}
}

// endregion

// region same

func TestSameSeedSamePod(t *testing.T) {
	first := pod(rand.New(rand.NewPCG(5, 1)), 50)
	again := pod(rand.New(rand.NewPCG(5, 1)), 50)
	if first != again {
		t.Errorf("one seed gave two pods: %s and %s", first, again)
	}
}

// endregion

func TestPodLength(t *testing.T) {
	dice := rand.New(rand.NewPCG(1, 1))
	for _, peas := range []int{0, 1, 8} {
		if row := pod(dice, peas); len(row) != peas {
			t.Errorf("%d peas asked for, got %q", peas, row)
		}
	}
}
