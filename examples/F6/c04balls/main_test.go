package main

import (
	"math"
	"testing"
)

func Example() {
	main()
	// Output:
	// 0.025  240.0000  ribosome
	// 1  6.0000  round bacterium
	// 5  1.2000  yeast
	// 120  0.0500  human egg
	// 1250  0.0048  frog egg
}

func TestRatios(t *testing.T) {
	for w, want := range map[float64]float64{
		0.025: 240, 1: 6, 5: 1.2, 120: 0.05, 1250: 0.0048,
	} {
		s, v := ballSizes(w)
		if math.Abs(s/v-want) > 1e-9 {
			t.Errorf("width %v: %v, want %v", w, s/v, want)
		}
	}
}
