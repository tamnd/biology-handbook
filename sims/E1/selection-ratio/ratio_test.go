package main

import (
	"math"
	"math/big"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// There is no chance in this model, so each test makes one run for each case
// and has no standard error. The limits below are the rounding of the computer.

// nextExact is the function next in fractions of whole numbers, with no
// rounding.
func nextExact(first, second, w *big.Rat) (*big.Rat, *big.Rat) {
	grown := new(big.Rat).Mul(w, first)
	total := new(big.Rat).Add(grown, second)
	return grown.Quo(grown, total), new(big.Rat).Quo(second, total)
}

// The ratio is multiplied by exactly w in each generation. The test does the
// steps of the model in fractions, so the two sides must be equal, with no
// error. It also checks that the program, which rounds, stays with the
// fractions: the limit is 1e-12 of the value, and 50 steps with about five
// roundings of 1.1e-16 each give at most 3e-14.
func TestRatioIsMultipliedByExactlyW(t *testing.T) {
	const generations = 50
	for _, c := range []struct{ w, start *big.Rat }{
		{big.NewRat(21, 20), big.NewRat(1, 100)},
		{big.NewRat(6, 5), big.NewRat(1, 100)},
		{big.NewRat(19, 20), big.NewRat(1, 2)},
		{big.NewRat(1, 1), big.NewRat(1, 5)},
		{big.NewRat(2, 1), big.NewRat(1, 1000)},
	} {
		first, second := c.start, new(big.Rat).Sub(big.NewRat(1, 1), c.start)
		w, _ := c.w.Float64()
		start, _ := c.start.Float64()
		program := follow(w, start, generations)
		for g := 1; g <= generations; g++ {
			before := new(big.Rat).Quo(first, second)
			first, second = nextExact(first, second, c.w)
			after := new(big.Rat).Quo(first, second)
			if after.Cmp(before.Mul(before, c.w)) != 0 {
				t.Fatalf("w = %v, generation %d: the ratio is not multiplied by w", c.w, g)
			}
			if new(big.Rat).Add(first, second).Cmp(big.NewRat(1, 1)) != 0 {
				t.Fatalf("w = %v, generation %d: the shares do not add to 1", c.w, g)
			}
			want, _ := first.Float64()
			if got := program[g].first; math.Abs(got/want-1) > 1e-12 {
				t.Fatalf("w = %v, generation %d: the program gives the share %g, the fractions give %g", c.w, g, got, want)
			}
		}
	}
}

// After t generations the ratio is the ratio at the start times w^t. The limit
// is 1e-11 of the value, for the rounding of 300 steps.
func TestRatioAfterManyGenerations(t *testing.T) {
	const start = 0.01
	for _, w := range sweep {
		for g, s := range follow(w, start, 300) {
			want := start / (1 - start) * math.Pow(w, float64(g))
			if got := s.first / s.second; math.Abs(got/want-1) > 1e-11 {
				t.Fatalf("w = %g, generation %d: ratio %g, want %g", w, g, got, want)
			}
		}
	}
}

// With w above 1 the share tends to 1, with w = 1 it stays, and with w below 1
// it tends to 0.
func TestWhoWins(t *testing.T) {
	last := func(w float64) float64 { return follow(w, 0.01, 3000)[3000].first }
	if got := last(1.02); 1-got > 1e-12 {
		t.Errorf("w = 1.02: the share is %g, want 1", got)
	}
	if got := last(1); math.Abs(got-0.01) > 1e-12 {
		t.Errorf("w = 1: the share is %g, want 0.01", got)
	}
	if got := last(0.95); got > 1e-12 {
		t.Errorf("w = 0.95: the share is %g, want 0", got)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	data, err := os.ReadFile(filepath.Join(dir, "clones.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.Count(string(data), "\n"); got != 303 {
		t.Errorf("clones.csv has %d lines, want 303", got)
	}
	if _, err := os.Stat(filepath.Join(dir, "summary.json")); err != nil {
		t.Error(err)
	}
}

func TestBadFlags(t *testing.T) {
	var b strings.Builder
	for _, args := range [][]string{{"-w", "0"}, {"-w", "NaN"}, {"-start", "0"}, {"-start", "1"}, {"-generations", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
