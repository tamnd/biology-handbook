package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func heavyThenLight(rounds int) setup {
	return setup{heavy: true, food: strings.Repeat("L", rounds), helices: 1, pieces: 100, seed: 20270101}
}

// After n rounds in light food two of the 2^n helices hold an old strand, so
// the hybrid share is 2/2^n. This is the count of the proposition of Chapter 3.
func TestTwoOldStrands(t *testing.T) {
	const rounds = 10
	for n, b := range grow(models[0], heavyThenLight(rounds)) {
		if n == 0 {
			continue
		}
		want := 2 / math.Pow(2, float64(n))
		if b.helices != 1<<n || b.hybrid != want || b.heavy != 0 || b.between != 0 || b.light != 1-want {
			t.Errorf("after %d rounds: %+v, want a hybrid share of %g", n, b, want)
		}
	}
}

// Rounds in heavy food before the switch change nothing, for each model.
func TestHeavyFoodKeepsHeavy(t *testing.T) {
	for _, m := range models {
		with, without := heavyThenLight(4), heavyThenLight(4)
		with.food = "HHH" + with.food
		seen := grow(m, with)
		for round := range 4 {
			if seen[round].heavy != 1 {
				t.Errorf("%s: not all heavy after %d heavy rounds", m.name, round)
			}
		}
		if m.name == "dispersive" {
			continue // its later rounds depend on chance
		}
		for n, b := range grow(m, without) {
			if got := seen[3+n]; got.hybrid != b.hybrid || got.light != b.light || got.heavy != b.heavy {
				t.Errorf("%s: %d light rounds give %+v, and %+v with heavy rounds before", m.name, n, b, got)
			}
		}
	}
}

// The conservative model keeps one heavy helix and never has a hybrid.
func TestConservative(t *testing.T) {
	for n, b := range grow(models[1], heavyThenLight(8)) {
		if want := 1 / math.Pow(2, float64(n)); b.heavy != want || b.hybrid != 0 || b.between != 0 || b.light != 1-want {
			t.Errorf("after %d rounds: %+v, want a heavy share of %g", n, b, want)
		}
	}
}

// No model loses an old piece. So the heavy share of all the DNA is 1/2^n in
// each of them, and the mean density cannot tell the models apart.
func TestOldPiecesStay(t *testing.T) {
	for _, m := range models {
		for n, b := range grow(m, heavyThenLight(8)) {
			if want := 1 / math.Pow(2, float64(n)); math.Abs(b.mean-want) > 1e-12 {
				t.Errorf("%s, %d rounds: heavy share %g, want %g", m.name, n, b.mean, want)
			}
		}
	}
}

// One light round cannot part the first and the third model, and the second
// round or heating can.
func TestWhatPartsTheModels(t *testing.T) {
	half, scattered := grow(models[0], heavyThenLight(2)), grow(models[2], heavyThenLight(2))
	if half[1].hybrid != 1 || scattered[1].hybrid != 1 {
		t.Error("after one round the two models do not give one hybrid band")
	}
	if half[2].hybrid != 0.5 || half[2].light != 0.5 || scattered[2].between != 1 {
		t.Errorf("after two rounds: %+v and %+v", half[2], scattered[2])
	}
	if half[1].heavyStrands != 0.5 || half[1].lightStrands != 0.5 || scattered[1].mixedStrands != 1 {
		t.Errorf("after heating: %+v and %+v", half[1], scattered[1])
	}
}

// After two light rounds the heavy pieces of a helix of the dispersive model
// are a count of coins: 100 tosses, one half each. So the heavy share of its
// 200 pieces has the mean 1/4 and the spread 0.025. The limits are 4 standard
// errors for 4,000 helices, each from a parent of its own.
func TestSpreadOfTheDispersiveModel(t *testing.T) {
	rng := rand.New(rand.NewPCG(20270101, 3))
	old := helix{even(100, true), even(100, true)}
	const parents = 4000
	sum, squares := 0.0, 0.0
	for range parents {
		child, _ := dispersive(old, false, rng)
		grandchild, _ := dispersive(child, false, rng)
		x := heavyShare(grandchild[0], grandchild[1])
		sum += x
		squares += (x - 0.25) * (x - 0.25)
	}
	if mean := sum / parents; math.Abs(mean-0.25) > 4*0.025/math.Sqrt(parents) {
		t.Errorf("mean %g, want 0.25", mean)
	}
	if spread := math.Sqrt(squares / parents); math.Abs(spread-0.025) > 4*0.025/math.Sqrt(2*parents) {
		t.Errorf("spread %g, want 0.025", spread)
	}
}

// Light DNA, one round in heavy food and one in light food: the question of
// Chapter 3. One hybrid band, and then half hybrid and half light.
func TestHeavyForOneRound(t *testing.T) {
	seen := grow(models[0], setup{food: "HL", helices: 1, pieces: 100})
	if seen[1].hybrid != 1 || seen[2].hybrid != 0.5 || seen[2].light != 0.5 {
		t.Errorf("%+v", seen)
	}
}

func TestOutput(t *testing.T) {
	var screen strings.Builder
	folder := t.TempDir()
	if err := run([]string{"-out", folder}, &screen); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"result.txt", "bands.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(folder, name)); err != nil {
			t.Error(err)
		}
	}
	if !strings.Contains(screen.String(), "n = 4: 2/2^n = 0.1250, and the semiconservative model gives 0.1250") {
		t.Error("the check of the hybrid share is not on the screen")
	}
}

func TestBadFlags(t *testing.T) {
	var screen strings.Builder
	for _, args := range [][]string{{"-start", "warm"}, {"-medium", ""}, {"-medium", "HXL"}, {"-medium", "LLLLLLLLLLLLL"},
		{"-helices", "0"}, {"-pieces", "0"}, {"-medium", "LLLLLLLLLLLL", "-helices", "100", "-pieces", "1000"}} {
		if err := run(args, &screen); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
