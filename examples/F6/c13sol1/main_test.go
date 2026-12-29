package main

import (
	"slices"
	"testing"
)

func TestFindAll(t *testing.T) {
	if got := findAll("GATTACAGATATA", "ATA"); !slices.Equal(got, []int{8, 10}) {
		t.Errorf("got %v, want [8 10]", got)
	}
	if got := findAll("AAAA", "AA"); !slices.Equal(got, []int{0, 1, 2}) {
		t.Errorf("got %v, want [0 1 2]", got)
	}
}
