package main

import (
	"math"
	"testing"
)

func Example() {
	main()
	// Output:
	// bacterium 0.52
	// yeast     65.45
	// human egg 904778.68
}

// A ball twice as wide holds eight times as much.
func TestTwiceAsWide(t *testing.T) {
	if r := ballVolume(10) / ballVolume(5); math.Abs(r-8) > 1e-9 {
		t.Errorf("ratio %v, want 8", r)
	}
	if r := ballVolume(120) / ballVolume(5); math.Abs(r-13824) > 1e-6 {
		t.Errorf("yeast cells in one egg %v, want 13824", r)
	}
}
