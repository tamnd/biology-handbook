package main

import (
	"math"
	"testing"
)

func TestNoRange(t *testing.T) {
	if !math.IsNaN(place(181, 181, 181, 60, 385)) {
		t.Error("want NaN")
	}
	if !math.IsInf(place(190, 181, 181, 60, 385), 1) {
		t.Error("want +Inf")
	}
}
