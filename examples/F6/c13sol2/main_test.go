package main

import "testing"

func TestCountExtra(t *testing.T) {
	reads := []string{"ACG", "TTT", "ACG", "GGA", "ACG", "TTT"}
	if n := countExtra(reads); n != 3 {
		t.Errorf("%d, want 3", n)
	}
	if reads[0] != "ACG" || reads[1] != "TTT" {
		t.Error("the slice of the caller has changed")
	}
}
