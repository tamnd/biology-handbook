package main

import (
	"math/rand/v2"
	"testing"
)

func TestCountFaces(t *testing.T) {
	const throws = 60000
	counts := countFaces(rand.New(rand.NewPCG(11, 1)), throws)
	if counts[0] != 0 {
		t.Errorf("the face 0 came up %d times", counts[0])
	}
	sum := 0
	for face := 1; face <= 6; face++ {
		sum += counts[face]
		// 10,000 expected; the standard deviation is 91.3, and
		// five of them are 457.
		if counts[face] < 10000-457 || counts[face] > 10000+457 {
			t.Errorf("face %d: %d of %d", face, counts[face], throws)
		}
	}
	if sum != throws {
		t.Errorf("%d throws counted, want %d", sum, throws)
	}
}
