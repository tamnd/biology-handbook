package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so the tests permit only the rounding of the
// computer, or the known error of the steps of one minute.

// With a doubling time of 2 hours, 8 hours are 4 doublings: 16 times as many
// cells. The 480 steps round at each step, so the last digits may differ by
// 1 part in 10^11.
func TestSixteenTimesInEightHours(t *testing.T) {
	day := grow(2, math.Inf(1), 24, 60)
	for h, want := range map[int]float64{0: 1, 2: 2, 4: 4, 6: 8, 8: 16, 24: 4096} {
		if got := day[h].cells; math.Abs(got/want-1) > 1e-11 {
			t.Errorf("after %d hours: %g cells for each cell, want %g", h, got, want)
		}
	}
	for double := 1; double <= 8; double++ {
		if got, want := grow(float64(double), math.Inf(1), 24, 60)[24].cells, math.Pow(2, 24/float64(double)); math.Abs(got/want-1) > 1e-11 {
			t.Errorf("doubling in %d hours: %g after a day, want %g", double, got, want)
		}
	}
}

// A new cell takes one share of sugar, so cells and sugar together stay the
// same at each hour.
func TestNothingIsLost(t *testing.T) {
	for _, sugar := range []float64{0.5, 30, 5000} {
		for h, d := range grow(2, sugar, 72, 60) {
			if math.Abs((d.cells+d.sugar)/(1+sugar)-1) > 1e-12 || d.sugar < 0 {
				t.Fatalf("sugar for %g cells, %d hours: %g cells and sugar for %g", sugar, h, d.cells, d.sugar)
			}
		}
	}
}

// With small steps the model with sugar is the S-shaped curve of growth
// with a limit: K/(1 + (K - 1) exp(-r K t/(K - 1))), with K the largest number
// of cells and r = ln 2/2 for each hour. The steps of one minute are off by
// less than 1 percent, and steps that are half as long by half as much.
func TestLimitedGrowth(t *testing.T) {
	const sugar, hours = 30, 24
	const k, r = 1 + sugar, math.Ln2 / 2
	worst := func(steps int) float64 {
		off := 0.0
		for h, d := range grow(2, sugar, hours, steps) {
			want := k / (1 + (k-1)*math.Exp(-r*k*float64(h)/(k-1)))
			off = max(off, math.Abs(d.cells/want-1))
		}
		return off
	}
	one, half := worst(60), worst(120)
	t.Logf("steps of 1 minute are off by at most %.2g, of half a minute by %.2g", one, half)
	if one > 0.01 || math.Abs(one/half-2) > 0.05 {
		t.Errorf("the steps are off by %g and %g, want below 0.01 and half of it", one, half)
	}
}

// Dough with much sugar grows like dough that never runs out, and dough with
// little sugar stops at the number of cells that the sugar feeds.
func TestTheTwoEnds(t *testing.T) {
	if got := grow(2, 1e6, 8, 60)[8].cells; math.Abs(got-16) > 0.001 {
		t.Errorf("with much sugar there are %g cells after 8 hours, want 16", got)
	}
	if got := grow(2, 30, 72, 60)[72].cells; math.Abs(got-31) > 1e-6 {
		t.Errorf("with sugar for 30 new cells there are %g cells in the end, want 31", got)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	table, err := os.ReadFile(filepath.Join(dir, "table.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.Count(string(table), "\n"); got != 27 {
		t.Errorf("table.csv has %d lines, want 27", got)
	}
	if !strings.Contains(string(table), "\n8,16,") {
		t.Error("the row of 8 hours in table.csv does not say 16")
	}
	for _, args := range [][]string{{"-double", "0"}, {"-hours", "0"}, {"-sugar", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
