package main

import (
	"math/rand/v2"
	"testing"
)

func TestDrawNests(t *testing.T) {
	nests := []nest{
		{[]float64{1, 2}},
		{[]float64{3, 4}},
		{[]float64{5, 6}},
	}
	dice := rand.New(rand.NewPCG(1, 1))
	for range 100 {
		again := drawNests(dice, nests)
		if len(again) != 6 {
			t.Fatalf("%d chicks, want 6", len(again))
		}
		for i := 0; i < 6; i += 2 {
			if again[i+1] != again[i]+1 {
				t.Errorf("a nest was torn apart: %v", again)
			}
		}
	}
	if got := len(drawChicks(dice, nests)); got != 6 {
		t.Errorf("%d single chicks, want 6", got)
	}
}
