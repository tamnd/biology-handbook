package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run.
func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// When the young need seven days or more, none flies away from a bucket that is
// emptied every seven days. This holds for each hour of hatching, so the test
// permits no exception: 20 seeds, 200 young in a day, for 8 weeks.
func TestNoneLeaves(t *testing.T) {
	for _, need := range []float64{7, 7.01, 7.18, 8, 10, 30} {
		for seed := range uint64(20) {
			young := brood(source(seed), 56, 200, need, 0)
			if got := left(young, 7, 56); got != 0 {
				t.Fatalf("%g days needed: %d of %d fly away", need, got, len(young))
			}
			if need < 30 && left(young, 0, 56) == 0 {
				t.Fatalf("%g days needed: none flies away from the bucket that nobody touches", need)
			}
		}
	}
	// One that hatches in the moment after the bucket was emptied.
	if _, flies := (mosquito{7, 7}).fate(7); flies {
		t.Error("a young one that needs 7 days flies away")
	}
	if day, flies := (mosquito{7, 6.99}).fate(7); !flies || math.Abs(day-13.99) > 1e-12 {
		t.Error("a young one that needs less than 7 days does not fly away")
	}
}

// All days in the table of the source are above seven, so none flies away at
// any of its temperatures when all young are alike. Warmer water and more food
// make the time shorter.
func TestMeasuredDays(t *testing.T) {
	for i, m := range measured {
		if m.plentyOfFood <= 7 || m.allFed <= m.plentyOfFood {
			t.Errorf("%d °C: %g and %g days", m.celsius, m.plentyOfFood, m.allFed)
		}
		if i > 0 && (m.plentyOfFood >= measured[i-1].plentyOfFood || m.allFed >= measured[i-1].allFed) {
			t.Errorf("%d °C is not faster than %d °C", m.celsius, measured[i-1].celsius)
		}
		if got := escape(m.plentyOfFood, 0, 7); got != 0 {
			t.Errorf("%d °C: a share of %g flies away", m.celsius, got)
		}
	}
}

// When the young need less than seven days, the share (7 - days)/7 flies away:
// 2 of 7 when they need five days. With a spread of one day, the share comes
// from a formula, and some fly away even when the mean is above seven. With
// n = 112,000 young, a share p may be off by 4 sqrt(p(1 - p)/n), at most 0.006.
// With new seeds, a correct program fails one of the eight comparisons about
// once in 2,000 times.
func TestShareThatLeaves(t *testing.T) {
	if got := escape(5, 0, 7); math.Abs(got-2.0/7) > 1e-15 {
		t.Errorf("five days needed: the share is %g, want 2/7", got)
	}
	for i, need := range []float64{2, 5, 6.5, 7.18} {
		for _, spread := range []float64{0, 1} {
			young := brood(source(uint64(i)), 56, 2000, need, spread)
			got, want := float64(left(young, 7, 56))/float64(len(young)), escape(need, spread, 7)
			limit := 4 * math.Sqrt(want*(1-want)/float64(len(young)))
			t.Logf("%g days needed, spread %g: share %.4f, want %.4f, limit %.4f", need, spread, got, want, limit)
			if math.Abs(got-want) > limit {
				t.Errorf("%g days needed, spread %g: share %g, want %g", need, spread, got, want)
			}
		}
	}
}

// Each young one that has hatched is in the water, has flown away or was
// thrown out. In the bucket that nobody touches, none was thrown out. In the
// other one, the water is empty on each seventh evening.
func TestDiary(t *testing.T) {
	young := brood(source(3), 56, 10, 5, 0)
	for d := 0; d <= 56; d++ {
		if in, gone := evening(young, 0, d); in+gone != 10*d {
			t.Errorf("day %d: %d in the water and %d flown away, want %d together", d, in, gone, 10*d)
		}
		in, gone := evening(young, 7, d)
		if d%7 == 0 && in != 0 {
			t.Errorf("day %d: %d in the water of the bucket that was emptied", d, in)
		}
		if in+gone > 10*d {
			t.Errorf("day %d: %d in the water and %d flown away, more than hatched", d, in, gone)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"diary.csv": 59, "temperatures.csv": 10, "needed.csv": 11, "every.csv": 16, "result.txt": 0, "summary.json": 0} {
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
	for _, args := range [][]string{{"-temperature", "25"}, {"-days", "0.5"}, {"-spread", "3"}, {"-every", "0"}, {"-weeks", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
