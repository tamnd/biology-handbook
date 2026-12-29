package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so each test makes one run for each case.

var (
	standard = model{a: 1, b: 0.02, c: 0.5, d: 0.001}
	start    = []float64{1000, 50}
)

func off(got, want float64) float64 { return math.Abs(got/want - 1) }

// The quantity V does not change along a solution, so all of its change is the
// error of the method. The rule has order 4: half the step must give at most
// about 1/16 of the change, and the test asks for 1/14. With a step of 0.01
// years the change in 100 years must stay below 1e-8 of a unit of V.
func TestVStaysConstant(t *testing.T) {
	for _, s := range [][]float64{{1000, 50}, {600, 50}, {500, 10}} {
		before := 0.0
		for i, n := range []int{500, 1000, 2000, 4000} {
			change, err := standard.drift(standard.solve(s, 100, n))
			if err != nil {
				t.Fatal(err)
			}
			t.Logf("start %v, step %g: V changes by at most %.2e, falls by %.1f", s, 100/float64(n), change, before/change)
			if i > 0 && before/change < 14 {
				t.Errorf("start %v: with %d steps the change falls by %g only", s, n, before/change)
			}
			before = change
		}
		if change, _ := standard.drift(standard.solve(s, 100, 10000)); change > 1e-8 {
			t.Errorf("start %v: V changes by %g", s, change)
		}
	}
}

// Worked by hand: at rest there are 0.5/0.001 = 500 prey and 1/0.02 = 50
// hunters, and nothing changes there. At 1000 prey and 50 hunters the prey
// neither grow nor fall, and the hunters gain 50 - 25 = 25 each year.
func TestByHand(t *testing.T) {
	if s := standard.change(0, []float64{500, 50}); math.Abs(s[0]) > 1e-12 || math.Abs(s[1]) > 1e-12 {
		t.Errorf("at rest the rates are %v", s)
	}
	if s := standard.change(0, start); math.Abs(s[0]) > 1e-12 || math.Abs(s[1]-25) > 1e-12 {
		t.Errorf("at the start the rates are %v, want 0 and 25", s)
	}
}

// The means over one round are the level at rest, c/d and a/b, for a small
// round and for a large one, with fishing and with none. The limit is 1e-6 of
// the level.
func TestMeans(t *testing.T) {
	for _, e := range []float64{0, 0.2, 0.5} {
		m := standard.fished(e)
		for _, s := range [][]float64{{550, 50}, {1000, 50}, {2000, 30}, {100, 100}} {
			r, err := m.round(s, 0.01)
			if err != nil {
				t.Fatal(err)
			}
			t.Logf("fishing %g, start %v: a round takes %.4f years, means %.4f and %.4f", e, s, r.years, r.mean[prey], r.mean[hunters])
			if off(r.mean[prey], (0.5+e)/0.001) > 1e-6 || off(r.mean[hunters], (1-e)/0.02) > 1e-6 {
				t.Errorf("fishing %g, start %v: the means are %v", e, s, r.mean)
			}
		}
	}
}

// A round closes: after its time, both numbers are back. A very small round
// takes 2 pi/sqrt(a c) years, and larger rounds take longer.
func TestRound(t *testing.T) {
	small, err := standard.round([]float64{500.5, 50}, 0.01)
	if err != nil {
		t.Fatal(err)
	}
	if off(small.years, standard.smallRound()) > 1e-5 {
		t.Errorf("a small round takes %g years, want %g", small.years, standard.smallRound())
	}
	before := small.years
	for _, x := range []float64{750, 1000, 2000} {
		r, err := standard.round([]float64{x, 50}, 0.01)
		if err != nil {
			t.Fatal(err)
		}
		last := r.points[len(r.points)-1].Y
		if off(last[prey], x) > 1e-6 || off(last[hunters], 50) > 1e-6 || off(r.most[prey], x) > 1e-6 {
			t.Errorf("from %g prey the round ends at %v", x, last)
		}
		if r.years <= before {
			t.Errorf("from %g prey a round takes %g years, not more than %g", x, r.years, before)
		}
		before = r.years
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"course.csv": 503, "loops.csv": 605, "drift.csv": 8, "fishing.csv": 8, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-a", "0"}, {"-prey", "-1"}, {"-hunters", "NaN"}, {"-fishing", "1"}, {"-step", "100"}, {"-step", "10"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
