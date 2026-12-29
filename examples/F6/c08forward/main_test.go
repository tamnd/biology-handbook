package main

import "testing"

// The function forgets to turn the strand. Taken twice it gives the
// start all the same, so the test of the rule does not find the fault.
func TestForgetsToTurn(t *testing.T) {
	once, err := reverseComplement("ATGCA")
	if once != "TACGT" || err != nil {
		t.Errorf("got %q, %v", once, err)
	}
	if twice, _ := reverseComplement(once); twice != "ATGCA" {
		t.Errorf("twice gave %q", twice)
	}
}
