package main

import (
	"math"
	"testing"
)

func TestScoreOf(t *testing.T) {
	for chance, want := range map[float64]float64{
		1: 0, 0.1: 10, 0.01: 20, 0.001: 30,
	} {
		if got := scoreOf(chance); math.Abs(got-want) > 1e-9 {
			t.Errorf("%g: %g, want %g", chance, got, want)
		}
	}
}
