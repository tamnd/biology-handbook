package main

import (
	"math"
	"testing"
)

func TestFairAndUnfair(t *testing.T) {
	right, wrong := wins(false, 5), wins(true, 5)
	for i, n := range right {
		if math.Abs(float64(n)-worlds/12.0) > 200 {
			t.Errorf("place %d wins %d of %d", i, n, worlds)
		}
	}
	if wrong[11] < 2*wrong[0] {
		t.Errorf("same slice: first %d, last %d", wrong[0], wrong[11])
	}
}
