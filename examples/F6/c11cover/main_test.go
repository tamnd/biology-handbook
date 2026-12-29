package main

import (
	"math/rand/v2"
	"testing"
)

// With one bird in the sample each resample is that bird, so the
// interval is one point. It holds the truth when the bird is the
// middle one of the three: in one third of the samples.
func TestOneBird(t *testing.T) {
	dice := rand.New(rand.NewPCG(1, 1))
	got, err := hits(dice, []float64{1, 2, 3}, 2, 1, 3000)
	if err != nil {
		t.Fatal(err)
	}
	// 1,000 expected; the standard deviation is 25.8, and four of
	// them are 103.
	if got < 1000-103 || got > 1000+103 {
		t.Errorf("%d of 3000 hits, want about 1000", got)
	}
}

// An island where all birds are alike has only hits.
func TestAllAlike(t *testing.T) {
	dice := rand.New(rand.NewPCG(1, 1))
	got, err := hits(dice, []float64{5, 5, 5}, 5, 4, 20)
	if err != nil || got != 20 {
		t.Errorf("%d of 20 hits, %v", got, err)
	}
}

func TestIsland(t *testing.T) {
	birds, _, err := readPenguins(
		"../../../data/F6/penguins/extract/penguins-raw.csv")
	if err != nil || len(birds) != 342 {
		t.Errorf("%d birds, %v; want 342", len(birds), err)
	}
}
