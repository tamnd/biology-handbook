package main

import "testing"

// Scores 40, 40, 40, 10 promise 0.1003 wrong letters. This program
// says 0.0022.
func TestAverageHidesTheBadLetter(t *testing.T) {
	if got := wrongLetters("III+"); got > 0.01 {
		t.Errorf("%g, want the wrong number 0.0022", got)
	}
}
