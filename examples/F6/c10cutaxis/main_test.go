package main

import (
	"math"
	"testing"
)

func TestRatio(t *testing.T) {
	whole := barHeight(gentooMeanGrams, 0) / barHeight(adelieMeanGrams, 0)
	cut := barHeight(gentooMeanGrams, 3600) / barHeight(adelieMeanGrams, 3600)
	if math.Abs(whole-1.3716) > 0.001 || math.Abs(cut-14.66) > 0.01 {
		t.Errorf("got %.4f and %.4f", whole, cut)
	}
}
