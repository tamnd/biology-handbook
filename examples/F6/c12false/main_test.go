package main

import "testing"

// The fault shows itself with the blinker, whose next step is known.
func TestInPlaceIsWrong(t *testing.T) {
	start := []string{".....", ".....", ".###.", ".....", "....."}
	tall := []string{".....", "..#..", "..#..", "..#..", "....."}
	right, wrong := fromText(start...).next(), fromText(start...).nextInPlace()
	differ := false
	for row, want := range tall {
		if right.line(row) != want {
			t.Errorf("new grid, row %d: got %s, want %s", row, right.line(row), want)
		}
		differ = differ || wrong.line(row) != want
	}
	if !differ {
		t.Error("the grid changed in place gives the right answer")
	}
}
