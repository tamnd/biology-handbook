package main

import "testing"

// The sign I has the score 40 and the chance 0.0001. This program
// takes its code 73 for the score.
func TestForgetsThe33(t *testing.T) {
	if got := wrongLetters("I"); got > 0.000001 {
		t.Errorf("%g, want a number that is far too small", got)
	}
}
