package main

import (
	"math"
	"testing"
)

func Example() {
	main()
	// Output:
	// one doubling in 89 min
	// no answer: doubling time: no growth from 2100000 to 520000
}

func TestKnownGrowth(t *testing.T) {
	m, err := doublingMinutes(100, 800, 270)
	if err != nil || math.Abs(m-90) > 1e-9 {
		t.Errorf("%v, %v, want 90", m, err)
	}
	if _, err := doublingMinutes(100, 100, 270); err == nil {
		t.Error("a culture that did not grow has no doubling time")
	}
	if _, err := doublingMinutes(0, 100, 270); err == nil {
		t.Error("growth from nothing has no doubling time")
	}
	// The spread of a count of 21 cells: 16 and 26.
	for n, want := range map[int]float64{16: 111, 26: 78} {
		m, _ := doublingMinutes(520000, cellsPerMl(n, 10), 180)
		if math.Round(m) != want {
			t.Errorf("count %d: %v, want %v", n, m, want)
		}
	}
}
