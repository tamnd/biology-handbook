package main

import (
	"math"
	"testing"
)

func TestChance(t *testing.T) {
	for score, want := range map[int]float64{
		0: 1, 10: 0.1, 20: 0.01, 30: 0.001, 40: 0.0001,
	} {
		if got := chance(score); math.Abs(got-want) > 1e-12 {
			t.Errorf("chance(%d) = %g, want %g", score, got, want)
		}
	}
}
