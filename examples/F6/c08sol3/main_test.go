package main

import "testing"

func TestEnds(t *testing.T) {
	if got := ends("GTGAAATAA", 0, 1, false); len(got) != 0 {
		t.Errorf("got %v", got)
	}
	if got := ends("GTGAAATAA", 0, 1, true); len(got) != 1 || got[0] != 9 {
		t.Errorf("got %v", got)
	}
}
