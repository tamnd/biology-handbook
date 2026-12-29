package main

import "testing"

// region self
func TestDegreeDaysItself(t *testing.T) {
	want := degreeDays(4, 20, 10)
	got := degreeDays(4, 20, 10)
	if got != want {
		t.Errorf("got %g; want %g", got, want)
	}
}

// endregion

// The function is the wrong one of the chapter, and the test above passes.
func TestItIsWrong(t *testing.T) {
	if got := degreeDays(4, 20, 10); got != 2 {
		t.Errorf("got %g; the fault gives 2", got)
	}
}
