package main

import "testing"

func TestPlace(t *testing.T) {
	for _, c := range []struct{ v, lo, hi, from, to, want float64 }{
		{170, 170, 235, 60, 385, 60},
		{181, 170, 235, 60, 385, 115},
		{235, 170, 235, 60, 385, 385},
		{160, 170, 235, 60, 385, 10},
		{3750, 2500, 6500, 300, 20, 212.5},
	} {
		if got := place(c.v, c.lo, c.hi, c.from, c.to); got != c.want {
			t.Errorf("place(%g): got %g, want %g", c.v, got, c.want)
		}
	}
}
