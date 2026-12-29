package main

import (
	"math/rand/v2"
	"slices"
	"testing"
)

const raw = "../../../data/F6/penguins/extract/penguins-raw.csv"

func TestMassesOf(t *testing.T) {
	birds, _, err := readPenguins(raw)
	if err != nil {
		t.Fatal(err)
	}
	gentoo := massesOf(birds, "Gentoo")
	if len(gentoo) != 123 {
		t.Errorf("%d Gentoo penguins, want 123", len(gentoo))
	}
	if heaviest := slices.Max(gentoo); heaviest != 6300 {
		t.Errorf("the heaviest has %g g, want 6300 g", heaviest)
	}
}

func TestTake(t *testing.T) {
	xs := []float64{1, 2, 3, 4, 5, 6, 7, 8}
	dice := rand.New(rand.NewPCG(1, 1))
	for range 1000 {
		some := take(dice, xs, 5)
		slices.Sort(some)
		if len(some) != 5 || len(slices.Compact(some)) != 5 {
			t.Fatalf("a value came twice, or one is missing: %v", some)
		}
	}
	if !slices.IsSorted(xs) {
		t.Errorf("take changed the slice of the caller: %v", xs)
	}
	all := take(dice, xs, len(xs))
	slices.Sort(all)
	if !slices.Equal(all, xs) {
		t.Errorf("all values taken: got %v, want %v", all, xs)
	}
}
