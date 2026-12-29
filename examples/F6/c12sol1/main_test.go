package main

import "testing"

// Stripes one row wide: a scale inside has 2 of its 8 neighbours in
// its own colour.
func TestStripes(t *testing.T) {
	skin := make([][]bool, size)
	for row := range skin {
		skin[row] = make([]bool, size)
		for col := range skin[row] {
			skin[row][col] = row%2 == 0
		}
	}
	if got := sameShare(skin, 5, 5); got != 0.25 {
		t.Errorf("inside: got %v, want 0.25", got)
	}
	if got := sameShare(skin, 0, 0); got != 1.0/3 {
		t.Errorf("corner: got %v, want 1/3", got)
	}
}
