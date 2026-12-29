package main

import "testing"

func TestAfter(t *testing.T) {
	r := read{"@made up", "GATTACA", "IIIII5I"}
	letter, score := after("GATTA", r)
	if letter != "C" || score != 20 {
		t.Errorf("got %q and %d, want C and 20", letter, score)
	}
	if letter, _ := after("TACA", r); letter != "" {
		t.Error("nothing stands behind the last letter")
	}
	if letter, _ := after("CCC", r); letter != "" {
		t.Error("the landmark is not in this read")
	}
}

func TestTurned(t *testing.T) {
	r := turned(read{"@made up", "GATTACA", "IIIII5+"})
	if r.letters != "TGTAATC" || r.scores != "+5IIIII" {
		t.Errorf("got %v", r)
	}
}
