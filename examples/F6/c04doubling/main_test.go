package main

import (
	"math"
	"testing"
)

// The second number is wrong on purpose: the arguments stand in a
// wrong order, and nothing complains.
func Example() {
	main()
	// Output:
	// 89
	// -89
}

// From 100 to 800 cells there are three doublings.
func TestThreeDoublings(t *testing.T) {
	if m := doublingMinutes(100, 800, 270); math.Abs(m-90) > 1e-9 {
		t.Errorf("%v, want 90", m)
	}
}
