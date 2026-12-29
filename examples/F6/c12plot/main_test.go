package main

import (
	"math/rand/v2"
	"slices"
	"testing"
)

func TestParents(t *testing.T) {
	p := parents(12, rand.New(rand.NewPCG(1, 1)))
	if len(p) != 12 || !slices.IsSorted(p) || p[0] < 0 || p[11] > 11 {
		t.Errorf("got %v", p)
	}
}
