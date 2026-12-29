package main

import "testing"

// The loop of the program never ends: after some hundred hours the
// step is too small to change the box, and the box is still below 400.
func TestBoxStopsBelowFull(t *testing.T) {
	mass, full := 200.0, 400.0
	for range 10000 {
		mass += 0.1 * (full - mass)
	}
	next := mass + 0.1*(full-mass)
	if mass >= full || next != mass {
		t.Errorf("mass %v, next %v: want a box stuck below %v", mass, next, full)
	}
}
