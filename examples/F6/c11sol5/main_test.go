package main

import (
	"math/rand/v2"
	"testing"
)

func TestPasses(t *testing.T) {
	dice := rand.New(rand.NewPCG(1, 1))
	if got := passes(dice, 0.25, 800, 1000); got < 998 {
		t.Errorf("the right function passes %d of 1000", got)
	}
	if got := passes(dice, 1, 80, 10); got != 0 {
		t.Errorf("all peas wrinkled, and %d of 10 pass", got)
	}
}
