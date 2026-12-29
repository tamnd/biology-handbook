package main

import (
	"math"
	"testing"
)

func Example() {
	main()
	// Output:
	// surface 78.5
	// volume  65.4
	// surface for each µm³ 1.20
}

// The surface over the volume of a ball is 6 over the width.
func TestSixOverWidth(t *testing.T) {
	for w := 0.5; w < 200; w *= 2 {
		s, v := ballSizes(w)
		if math.Abs(s/v-6/w) > 1e-9 {
			t.Errorf("width %v: %v, want %v", w, s/v, 6/w)
		}
	}
}
