package main

import (
	"math"
	"testing"
)

// The proposition: mean m = 3 and variance s^2/n = (14/3)/3.
func TestProposition(t *testing.T) {
	centre, variance := spread(allMeans([3]float64{1, 2, 6}))
	if math.Abs(centre-3) > 1e-9 {
		t.Errorf("mean %g, want 3", centre)
	}
	if math.Abs(variance-14.0/9) > 1e-9 {
		t.Errorf("variance %g, want 14/9", variance)
	}
}
