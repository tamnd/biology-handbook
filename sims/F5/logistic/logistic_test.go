package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/kinetics"
)

// The model has no chance in it, so each test makes one run for each case.

var standard = population{r: 0.5, k: 1000, start: 10}

// The curve of the program agrees with the closed solution. A step of 0.1/r
// gives an error of at most 1e-5 of the limit, from below and from above it.
func TestAgreesWithTheClosedSolution(t *testing.T) {
	for _, p := range []population{standard, {0.5, 1000, 1}, {2, 10, 9.9}, {0.01, 5e5, 100}, {0.5, 1000, 2000}} {
		n := 200 // to the time 20/r
		worst := p.worst(p.solve(20/p.r, n), 1)
		t.Logf("%+v: the largest error is %.1e of the limit", p, worst/p.k)
		if worst > 1e-5*p.k {
			t.Errorf("%+v: the largest error is %g", p, worst)
		}
	}
}

// The rule has order 4, so half the step gives 1/16 of the error. Straight
// steps have order 1, so they give 1/2. From the fifth step on, 1/16 hour with
// the standard numbers, the falls must be within 3 percent of 16 and of 2.
func TestErrorFalls(t *testing.T) {
	list := standard.errors(24, 8)
	for i := 1; i < len(list); i++ {
		good, straight := list[i-1].good/list[i].good, list[i-1].straight/list[i].straight
		t.Logf("step %g h: error %.3g, falls by %.2f; straight steps %.3g, falls by %.3f", list[i].step, list[i].good, good, list[i].straight, straight)
		if i >= 5 && (math.Abs(good/16-1) > 0.03 || math.Abs(straight/2-1) > 0.03) {
			t.Errorf("step %g h: the errors fall by %g and %g, want 16 and 2", list[i].step, good, straight)
		}
	}
}

// Worked by hand: 10 cells in the first hour grow at 0.5 times 10 times 0.99 =
// 4.95 cells each hour, so one straight step of an hour ends at 14.95. Half of
// the limit is there after ln(99)/0.5 = 9.19 hours, and the rate is then
// 0.5 times 1000/4 = 125 cells each hour, the largest of all.
func TestByHand(t *testing.T) {
	if got := standard.straight(1, 1)[1].Y[0]; math.Abs(got-14.95) > 1e-12 {
		t.Errorf("one straight step ends at %g, want 14.95", got)
	}
	half := standard.half()
	if math.Abs(half-9.1902) > 1e-4 || math.Abs(standard.at(half)-500) > 1e-9 {
		t.Errorf("half of the limit is there after %g hours, with %g cells", half, standard.at(half))
	}
	largest := 0.0
	for i := range 24001 {
		largest = math.Max(largest, kinetics.Logistic(standard.at(float64(i)/1000), standard.r, standard.k))
	}
	if math.Abs(largest-125) > 1e-4 {
		t.Errorf("the largest rate is %g, want 125", largest)
	}
}

// From a start between 0 and the limit, the curve only goes up and stays below
// the limit, up to rounding.
func TestStaysBelowTheLimit(t *testing.T) {
	before := 0.0
	for _, q := range standard.solve(60, 600) {
		if y := q.Y[0]; y <= before-1e-9 || y > standard.k*(1+1e-12) {
			t.Fatalf("at %g hours there are %g cells after %g", q.T, y, before)
		}
		before = q.Y[0]
	}
}

// Straight steps that are too long jump over the limit. With r times the step
// = 2.5 they end in a cycle of four values, as in the maps of Chapter 2, and
// the population itself does no such thing.
func TestLongStraightStepsMakeAFalseCycle(t *testing.T) {
	p := standard.straight(5000, 1000)
	last := func(i int) float64 { return p[len(p)-1-i].Y[0] }
	t.Logf("the last four values: %.4g %.4g %.4g %.4g", last(3), last(2), last(1), last(0))
	if math.Abs(last(0)-last(4)) > 1e-6 || math.Abs(last(0)-last(2)) < 1 || math.Abs(last(0)-last(1)) < 1 {
		t.Errorf("no cycle of four values: %g %g %g %g %g", last(4), last(3), last(2), last(1), last(0))
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"curve.csv": 243, "steps.csv": 27, "errors.csv": 10, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	if err := run([]string{"-start", "2000"}, &b); err != nil {
		t.Error(err)
	}
	for _, args := range [][]string{{"-r", "0"}, {"-k", "-1"}, {"-start", "NaN"}, {"-step", "30"}, {"-r", "1000"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
