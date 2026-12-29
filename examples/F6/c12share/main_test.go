package main

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestMeanStays(t *testing.T) {
	rng := rand.New(rand.NewPCG(2, 1))
	for k := range 13 {
		sum := 0
		for range 100000 {
			sum += nextCount(k, 12, rng)
		}
		if got := float64(sum) / 100000; math.Abs(got-float64(k)) > 0.03 {
			t.Errorf("from %d copies: mean %.3f", k, got)
		}
	}
}

func TestEndsStay(t *testing.T) {
	rng := rand.New(rand.NewPCG(2, 1))
	for range 1000 {
		if nextCount(0, 12, rng) != 0 || nextCount(12, 12, rng) != 12 {
			t.Fatal("a lost or fixed variant changed")
		}
	}
}

func TestSummary(t *testing.T) {
	mean, lost, fixed := summary([]int{0, 0, 4, 12}, 12)
	if mean != 16.0/48 || lost != 2 || fixed != 1 {
		t.Errorf("got %v %d %d", mean, lost, fixed)
	}
}
