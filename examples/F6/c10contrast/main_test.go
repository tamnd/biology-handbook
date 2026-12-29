package main

import (
	"math"
	"testing"
)

func TestContrast(t *testing.T) {
	for _, c := range []struct {
		colour
		want float64
	}{
		{colour{"white", 255, 255, 255}, 1},
		{colour{"black", 0, 0, 0}, 21},
		{colour{"grey", 0x77, 0x77, 0x77}, 4.48},
	} {
		if got := contrast(c.colour); math.Abs(got-c.want) > 0.005 {
			t.Errorf("%s: got %.3f, want %g", c.name, got, c.want)
		}
	}
}
