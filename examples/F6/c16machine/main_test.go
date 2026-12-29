package main

import "testing"

// The first version is wrong on purpose: an empty cell counts as zero birds.
func TestFirstVersionIsWrong(t *testing.T) {
	if got := meanBirds([]string{"4", "", "2"}); got != 2 {
		t.Errorf("got %v, and the chapter says 2", got)
	}
}

func TestMeanCounted(t *testing.T) {
	if mean, counted := meanCounted([]string{"4", "", "2"}); mean != 3 || counted != 2 {
		t.Errorf("got %v from %d records, want 3 from 2", mean, counted)
	}
}
