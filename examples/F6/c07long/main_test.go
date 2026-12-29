package main

import (
	"slices"
	"testing"
)

func TestLong(t *testing.T) {
	wide := [][]string{{"plant", "3", "6"}, {"A", "12", "31"}, {"B", "9", ""}}
	got := long(wide)
	if len(got) != 5 {
		t.Fatalf("got %d rows, want 5", len(got))
	}
	if !slices.Equal(got[2], []string{"A", "6", "31"}) {
		t.Errorf("row 2 is %v", got[2])
	}
	if !slices.Equal(got[4], []string{"B", "6", ""}) {
		t.Errorf("row 4 is %v", got[4])
	}
}
