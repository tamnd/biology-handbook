package main

import "testing"

func TestTrimEnd(t *testing.T) {
	got := trimEnd(read{letters: "GATTACA", scores: "II+III/"}, 20)
	if got.letters != "GATTAC" || got.scores != "II+III" {
		t.Errorf("got %+v", got)
	}
}
