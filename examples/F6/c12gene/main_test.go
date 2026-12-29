package main

import (
	"math"
	"math/rand/v2"
	"testing"
)

// A letter that is lost never comes back, and the row keeps its length.
func TestLostStaysLost(t *testing.T) {
	for s := range uint64(200) {
		all := run(12, s)
		alive := map[string]bool{}
		for _, c := range all[0] {
			alive[c] = true
		}
		for _, row := range all {
			now := map[string]bool{}
			for _, c := range row {
				if !alive[c] {
					t.Fatalf("seed %d: %s came back", s, c)
				}
				now[c] = true
			}
			if len(row) != 12 {
				t.Fatalf("seed %d: %d copies", s, len(row))
			}
			alive = now
		}
	}
}

// Two copies become one letter with chance 1/2 in each generation,
// so the mean time is 2 generations.
func TestTwoCopies(t *testing.T) {
	sum := 0
	for s := range uint64(20000) {
		sum += len(run(2, s)) - 1
	}
	if got := float64(sum) / 20000; math.Abs(got-2) > 0.06 {
		t.Errorf("mean time %.3f, want 2", got)
	}
}

func TestEachLetterTheSameChance(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 1))
	counts := map[string]int{}
	for range 100000 {
		for _, c := range nextGeneration([]string{"a", "b", "c", "d"}, rng) {
			counts[c]++
		}
	}
	for c, n := range counts {
		if math.Abs(float64(n)/400000-0.25) > 0.004 {
			t.Errorf("%s: %d of 400000", c, n)
		}
	}
}
