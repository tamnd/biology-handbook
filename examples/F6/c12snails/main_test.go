package main

import (
	"math"
	"math/rand/v2"
	"testing"
)

// With jumps the estimate by hand must hold. In a steady state the
// squares eaten in an hour, 400 (1 - (1 - 1/400)^20) times the green
// share, are the squares that grow back.
func TestJumpsAgreeWithEstimate(t *testing.T) {
	// g is the share at the start of the hour, e the share visited.
	e := 1 - math.Pow(1-1.0/(size*size), nSnail)
	want := regrow / (1 - (1-e)*(1-regrow))
	got := mean(share(20000, false, 3)[1001:])
	if math.Abs(got-want) > 0.01 {
		t.Errorf("got %.3f, want %.3f", got, want)
	}
}

func TestSnailStaysOnGlass(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 1))
	var s snail
	for range 100000 {
		s.walk(rng)
		if s.row < 0 || s.row >= size || s.col < 0 || s.col >= size {
			t.Fatalf("the snail left the glass at %d, %d", s.row, s.col)
		}
	}
}

func TestNoSnailsNoLoss(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 1))
	green, _ := newWorld(rng)
	oneHour(green, nil, rng)
	if count(green) != size*size {
		t.Error("squares were lost without a snail")
	}
}
