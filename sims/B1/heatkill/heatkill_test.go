package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The limits are 4.5 standard errors. With a new seed, one check goes wrong by
// chance about 7 times in a million when the numbers are large, and somewhat
// more often when few cells are left.
const limit = 4.5

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 8)) }

// near compares a share of n cases with the chance p.
func near(t *testing.T, name string, share, p float64, n int) {
	t.Helper()
	if e := math.Sqrt(p * (1 - p) / float64(n)); math.Abs(share-p) > limit*e {
		t.Errorf("%s: the share is %g, want %g with a standard error of %.2g", name, share, p, e)
	}
}

// The check of the chapter: after n decimal reduction times the share 10^-n is
// alive. Four values of D, each with its own seed and a million cells.
func TestTenthsSurvive(t *testing.T) {
	for i, d := range []float64{0.5, 2, 7, 30} {
		rows := follow(source(uint64(i)), kind{d: d}, 1000, 1000, 6)
		for n := 1; n <= 4; n++ {
			r := rows[n*looks]
			if r.n != float64(n) || r.minutes != float64(n)*d {
				t.Fatalf("the row of n = %d says %g and %g minutes", n, r.n, r.minutes)
			}
			near(t, "D = "+num(d)+", n = "+num(r.n), r.share, math.Pow10(-n), 1e6)
		}
	}
}

// Between the full steps the share is 10^-n too, so one half is left after
// 0.301 decimal reduction times.
func TestHalfLife(t *testing.T) {
	rng, k := source(21), kind{d: 2}
	const n = 200000
	longer := 0
	for range n {
		if k.life(rng) > 2*math.Log10(2) {
			longer++
		}
	}
	near(t, "after a half-life", float64(longer)/n, 0.5, n)
}

// A cell has no memory. Of the cells that are alive after 1, 2 or 3 D, a tenth
// is alive one D later.
func TestNoMemory(t *testing.T) {
	living := kind{d: 2}.heat(source(22), 2_000_000, 4)
	for n := 1; n <= 3; n++ {
		before, after := living[n*looks], living[(n+1)*looks]
		near(t, "the next D after "+num(float64(n)), float64(after)/float64(before), 0.1, before)
	}
}

// The program draws the time of death in one go. The long way gives the same:
// ask each living cell in each second whether it is hit, with the same chance.
func TestSecondBySecond(t *testing.T) {
	const cells, seconds = 200000, 120 // D is 2 minutes
	rng := source(23)
	hit := 1 - math.Pow(10, -1.0/seconds)
	living := cells
	for range seconds {
		for range living {
			if rng.Float64() < hit {
				living--
			}
		}
	}
	near(t, "second by second", float64(living)/cells, 0.1, cells)
	short := kind{d: 2}.heat(source(24), cells, 1)[looks]
	near(t, "in one go", float64(short)/cells, 0.1, cells)
}

// Below one cell for each flask the share becomes a chance: a flask with N
// cells holds a living one with the chance 1 - (1 - 10^-n)^N.
func TestFlasksWithALivingCell(t *testing.T) {
	const flasks = 20000
	rows := follow(source(25), kind{d: 1}, 100, flasks, 4)
	for n, want := range map[int]float64{1: 0.99997, 2: 0.63397, 3: 0.09521, 4: 0.00995} {
		r := rows[n*looks]
		if math.Abs(r.expectedAny/flasks-want) > 1e-5 {
			t.Errorf("n = %d: the formula gives %g, want %g", n, r.expectedAny/flasks, want)
		}
		near(t, "flasks after "+num(float64(n)), float64(r.withAny)/flasks, r.expectedAny/flasks, flasks)
	}
}

// With a few tough cells the line bends. After 5 D nearly all that live are
// tough: 1 in 100 cells, of which a tenth is left.
func TestToughCellsLeaveATail(t *testing.T) {
	k := kind{d: 2, tough: 0.01, times: 5}
	rows := follow(source(26), k, 1000, 1000, 5)
	for n := 1; n <= 5; n++ {
		near(t, "tough cells, n = "+num(float64(n)), rows[n*looks].share, k.alive(float64(n)), 1e6)
	}
	if got, want := k.alive(5), 0.99e-5+0.001; math.Abs(got-want) > 1e-15 {
		t.Errorf("the share after 5 D is %g, want %g", got, want)
	}
}

// The number of living cells can only fall.
func TestNoCellComesBack(t *testing.T) {
	for seed := range uint64(100) {
		living := kind{d: 2}.heat(source(seed), 500, 6)
		for i := 1; i < len(living); i++ {
			if living[0] != 500 || living[i] > living[i-1] {
				t.Fatalf("seed %d: %v", seed, living)
			}
		}
	}
}

func TestOutput(t *testing.T) {
	var a, b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir, "-flasks", "10"}, &a); err != nil {
		t.Fatal(err)
	}
	table, err := os.ReadFile(filepath.Join(dir, "survival.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.Count(string(table), "\n"); got != 27 {
		t.Errorf("survival.csv has %d lines, want 27", got)
	}
	for _, w := range []*strings.Builder{&a, &b} {
		if err := run([]string{"-flasks", "10", "-seed", "5"}, w); err != nil {
			t.Fatal(err)
		}
	}
	if a.String() != b.String() {
		t.Error("two runs with one seed give two results")
	}
	for _, args := range [][]string{{"-d", "0"}, {"-d", "NaN"}, {"-cells", "0"}, {"-flasks", "0"}, {"-cells", "100000", "-flasks", "100000"}, {"-steps", "13"}, {"-tough", "2"}, {"-times", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
