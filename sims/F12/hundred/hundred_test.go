package main

import (
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run.
func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// From 4 to 3 in 100 is a fall of exactly one quarter, and of exactly 1 person
// in 100. The fractions have no rounding.
func TestTwoWaysToSayIt(t *testing.T) {
	share, fewer := fall(4, 3)
	if share.Cmp(big.NewRat(1, 4)) != 0 || fewer.Cmp(big.NewRat(1, 1)) != 0 {
		t.Errorf("from 4 to 3: %s and %s, want 1/4 and 1", share.RatString(), fewer.RatString())
	}
	// The same quarter can be 10 people in 100.
	share, fewer = fall(40, 30)
	if share.Cmp(big.NewRat(1, 4)) != 0 || fewer.Cmp(big.NewRat(10, 1)) != 0 {
		t.Errorf("from 40 to 30: %s and %s, want 1/4 and 10", share.RatString(), fewer.RatString())
	}
}

// The drawing always has the numbers that were asked for, whatever the seed.
func TestPeople(t *testing.T) {
	for seed := range uint64(500) {
		for _, x := range [][3]int{{4, 3, 2}, {100, 0, 100}, {40, 30, 10}, {1, 1, 0}} {
			without, with, side, helped := 0, 0, 0, 0
			people := hundred(source(seed), x[0], x[1], x[2])
			for _, p := range people {
				if p.illWithout {
					without++
				}
				if p.illWith {
					with++
				}
				if p.side {
					side++
				}
				if p.illWithout && !p.illWith {
					helped++
				}
				if p.illWith && !p.illWithout {
					t.Fatal("the medicine made a person ill")
				}
			}
			if len(people) != 100 || without != x[0] || with != x[1] || side != x[2] || helped != x[0]-x[1] {
				t.Fatalf("seed %d: %d, %d, %d and %d helped, want %v", seed, without, with, side, helped, x)
			}
		}
	}
}

// Two groups of one person with the risks 40 and 30 in 100: the medicine does
// better with the chance 0.4 x 0.7 = 0.28, and the groups are equal with the
// chance 0.4 x 0.3 + 0.6 x 0.7 = 0.54.
func TestCompareByHand(t *testing.T) {
	better, same := compare(1, 40, 30)
	if math.Abs(better-0.28) > 1e-12 || math.Abs(same-0.54) > 1e-12 {
		t.Errorf("better %g and same %g, want 0.28 and 0.54", better, same)
	}
	for _, size := range []int{100, 1000, 10000} {
		sum := 0.0
		for _, p := range counts(size, 3) {
			sum += p
		}
		// The logarithms are near 100,000 at most, so a term is right to about
		// 1 part in 10^11.
		if math.Abs(sum-1) > 1e-9 {
			t.Errorf("%d people: the chances add up to %g", size, sum)
		}
	}
	// With no difference between the groups, better and worse are equally likely.
	better, same = compare(100, 4, 4)
	if math.Abs(2*better+same-1) > 1e-9 {
		t.Errorf("equal risks: better %g and same %g", better, same)
	}
}

// Trials that are played agree with the exact chance. With 4,000 trials a share
// p may be off by 4 standard errors, 4 sqrt(p(1 - p)/4000), at most 0.032. With
// a new seed, a correct program fails one of the two comparisons about once in
// 8,000 times.
func TestTrials(t *testing.T) {
	const trials = 4000
	for _, size := range []int{100, 1000} {
		rng := source(uint64(size))
		better := 0
		for range trials {
			if a, b := ill(rng, size, 4), ill(rng, size, 3); b < a {
				better++
			}
		}
		got := float64(better) / trials
		want, _ := compare(size, 4, 3)
		limit := 4 * math.Sqrt(want*(1-want)/trials)
		t.Logf("%d people in each group: better in %.3f of the trials, want %.3f, limit %.3f", size, got, want, limit)
		if math.Abs(got-want) > limit {
			t.Errorf("%d people: better in %g of the trials, want %g", size, got, want)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-trials", "20", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"people.csv": 102, "trials.csv": 5, "result.txt": 0, "summary.json": 0} {
		one, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		two, _ := os.ReadFile(filepath.Join(dirs[1], name))
		if string(one) != string(two) {
			t.Errorf("%s: two runs with one seed differ", name)
		}
		if got := strings.Count(string(one), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-without", "0"}, {"-with", "5"}, {"-side", "101"}, {"-trials", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
