package main

import (
	"slices"
	"testing"
)

// The function is wrong for names without the zero in front, and right with it.
func TestBusyMonths(t *testing.T) {
	got := busyMonths(map[string]int{"2": 139, "10": 45})
	if !slices.Equal(got, []string{"10", "2"}) {
		t.Error(got)
	}
	got = busyMonths(map[string]int{"02": 139, "10": 45})
	if !slices.Equal(got, []string{"02", "10"}) {
		t.Error(got)
	}
}
