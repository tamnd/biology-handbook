package main

import (
	"math"
	"testing"
)

// The word NaN passes as a number and spoils both means.
func TestTwoMeans(t *testing.T) {
	zero, left := twoMeans([]string{"1", "NaN"})
	if !math.IsNaN(zero) || !math.IsNaN(left) {
		t.Errorf("got %g and %g, want NaN and NaN", zero, left)
	}
}
