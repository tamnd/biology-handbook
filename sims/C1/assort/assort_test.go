package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// newRNG returns a fresh generator with a fixed seed so every test is
// repeatable.
func newRNG() *rand.Rand { return rand.New(rand.NewPCG(20270101, 1)) }

// TestGameteNoCrossHitsEveryLineUp checks that without crossing over three
// pairs give exactly the eight possible line-ups and no more, once enough
// gametes are drawn.
func TestGameteNoCrossHitsEveryLineUp(t *testing.T) {
	rng := newRNG()
	seen := map[string]bool{}
	for i := 0; i < 1000; i++ {
		seen[gamete(rng, 3, false, 1.5)] = true
	}
	if len(seen) != 8 {
		t.Fatalf("three pairs gave %d distinct gametes, want 8", len(seen))
	}
}

// TestNoCrossNeverExceedsLineUps checks that without crossing over the number
// of distinct gametes never passes 2^n.
func TestNoCrossNeverExceedsLineUps(t *testing.T) {
	rng := newRNG()
	for _, n := range []int{1, 2, 4, 6} {
		seen := map[string]bool{}
		for i := 0; i < 2000; i++ {
			seen[gamete(rng, n, false, 1.5)] = true
		}
		if got, want := len(seen), int(pow2(n)); got > want {
			t.Fatalf("pairs=%d gave %d distinct gametes, more than 2^%d = %d", n, got, n, want)
		}
	}
}

// TestCrossingOverCutsRepeats checks that switching crossing over on lowers the
// count of repeats for a middling number of pairs, where without it repeats are
// common.
func TestCrossingOverCutsRepeats(t *testing.T) {
	no := countRepeats(newRNG(), 8, 1000, false, 1.5)
	cr := countRepeats(newRNG(), 8, 1000, true, 1.5)
	if no == 0 {
		t.Fatal("expected repeats without crossing over at 8 pairs")
	}
	if cr >= no {
		t.Fatalf("crossing over gave %d repeats, not fewer than %d without it", cr, no)
	}
}

// TestRepeatsFallWithPairs checks that repeats are common for few pairs and all
// but gone for the full set of 23.
func TestRepeatsFallWithPairs(t *testing.T) {
	few := countRepeats(newRNG(), 5, 1000, false, 1.5)
	full := countRepeats(newRNG(), 23, 1000, false, 1.5)
	if few < 500 {
		t.Fatalf("5 pairs gave only %d repeats of 1000, expected most to repeat", few)
	}
	if full > 5 {
		t.Fatalf("23 pairs gave %d repeats of 1000, expected almost none", full)
	}
}

// TestExpectedRepeatsBounds checks the chance formula against its two clear
// ends: one pair almost always repeats, and twenty-three pairs almost never do.
func TestExpectedRepeatsBounds(t *testing.T) {
	if got := expectedRepeats(1, 1000); got < 997 {
		t.Fatalf("one pair expected %g repeats of 1000, want near 998", got)
	}
	if got := expectedRepeats(23, 1000); got > 0.2 {
		t.Fatalf("23 pairs expected %g repeats of 1000, want near 0", got)
	}
}

// TestSimAgreesWithChance checks that the simulation count sits near the count
// expected by chance for a case with plenty of repeats.
func TestSimAgreesWithChance(t *testing.T) {
	got := countRepeats(newRNG(), 10, 1000, false, 1.5)
	want := expectedRepeats(10, 1000)
	if math.Abs(float64(got)-want) > 60 {
		t.Fatalf("10 pairs gave %d repeats, chance says near %g", got, want)
	}
}

// TestDeterministic checks that the same seed gives the same count twice.
func TestDeterministic(t *testing.T) {
	a := countRepeats(newRNG(), 9, 1000, false, 1.5)
	b := countRepeats(newRNG(), 9, 1000, false, 1.5)
	if a != b {
		t.Fatalf("same seed gave %d then %d", a, b)
	}
}

// TestPoissonMean checks that the crossover count has about the mean asked for.
func TestPoissonMean(t *testing.T) {
	rng := newRNG()
	const draws = 20000
	sum := 0
	for i := 0; i < draws; i++ {
		sum += poisson(rng, 1.5)
	}
	mean := float64(sum) / draws
	if math.Abs(mean-1.5) > 0.05 {
		t.Fatalf("poisson mean %g, want near 1.5", mean)
	}
}

// TestRunNoOut checks the one line summary path.
func TestRunNoOut(t *testing.T) {
	var b strings.Builder
	if err := run([]string{"-pairs", "23", "-runs", "100"}, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(b.String(), "pairs=23") {
		t.Fatalf("summary line missing: %q", b.String())
	}
}

// TestRunWritesFiles checks that -out writes both files with a header row and a
// row for each number of pairs.
func TestRunWritesFiles(t *testing.T) {
	dir := t.TempDir()
	var b strings.Builder
	if err := run([]string{"-runs", "200", "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"repeats.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, name)); err != nil {
			t.Fatalf("missing %s: %v", name, err)
		}
	}
	data, err := os.ReadFile(filepath.Join(dir, "repeats.csv"))
	if err != nil {
		t.Fatal(err)
	}
	lines := strings.Count(strings.TrimSpace(string(data)), "\n") + 1
	if want := 1 + 1 + sweepMax; lines != want { // comment, header, one row per pair count
		t.Fatalf("repeats.csv has %d lines, want %d", lines, want)
	}
}

// TestRunRejectsBadFlags checks the guards on the flags.
func TestRunRejectsBadFlags(t *testing.T) {
	var b strings.Builder
	for _, args := range [][]string{{"-pairs", "0"}, {"-pairs", "64"}, {"-runs", "0"}, {"-rate", "-1"}} {
		if err := run(args, &b); err == nil {
			t.Fatalf("expected an error for %v", args)
		}
	}
}
