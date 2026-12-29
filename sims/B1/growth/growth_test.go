package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so the tests permit only the rounding of the
// computer, or the known error of the steps of one second.

var usual = culture{double: 60, lag: 60, start: 1e6, sugar: 1000, half: 5, feeds: 250000}

func lineOf(c culture, hours int) result {
	day := c.grow(60*hours, stepsInAMinute)
	return c.result(day, c.read(day))
}

// The check of the chapter. While there is plenty of food, the slope of the
// natural logarithm is ln 2 divided by the doubling time. Food is plentiful
// for sure when the half speed is at a millionth of a micromole.
func TestSlopeOfTheLine(t *testing.T) {
	for _, double := range []float64{20, 30, 59, 60, 90, 240} {
		for _, start := range []float64{1000, 1e6} {
			c := usual
			c.double, c.start, c.half = double, start, 1e-6
			r := lineOf(c, 48)
			if want := math.Ln2 / double; r.points < 3 || math.Abs(r.slope/want-1) > 1e-8 {
				t.Errorf("doubling in %g minutes from %g cells: slope %g from %d readings, want %g", double, start, r.slope, r.points, want)
			}
		}
	}
}

// In the default run the glucose is 200 times the amount for half speed. The
// speed at the start is 1000/1005 of full speed, and the exponential part ends
// at 98 percent of that, so the slope lies between the two.
func TestSlopeOfTheDefaultRun(t *testing.T) {
	r := lineOf(usual, 12)
	most := math.Ln2 / 60 * 1000 / 1005
	if r.slope > most || r.slope < 0.98*most {
		t.Errorf("slope %g, want from %g to %g", r.slope, 0.98*most, most)
	}
	t.Logf("slope %.6f, ln 2/60 = %.6f, doubling time from the line %.2f minutes", r.slope, math.Ln2/60, r.double)
}

// With as much glucose as gives half speed, the line has half the slope.
func TestThinFoodIsSlow(t *testing.T) {
	c := usual
	c.sugar, c.start = c.half, 100
	r := lineOf(c, 48)
	if want := math.Ln2 / 60 / 2; r.slope > want || r.slope < 0.98*want {
		t.Errorf("slope %g from %d readings, want just below %g", r.slope, r.points, want)
	}
}

// Each new cell takes its share, so the cells and the cells that the glucose
// can still feed have the same sum at each minute.
func TestNothingIsLost(t *testing.T) {
	for _, half := range []float64{1e-6, 5, 5000} {
		c := usual
		c.half = half
		total := c.start + c.sugar*c.feeds
		for minute, f := range c.grow(48*60, stepsInAMinute) {
			if off := math.Abs((f.cells+f.sugar*c.feeds)/total - 1); off > 1e-11 || f.sugar < 0 {
				t.Fatalf("half speed at %g, minute %d: the sum is off by %g, glucose %g", half, minute, off, f.sugar)
			}
		}
	}
}

// exactMinute is the time at which the exact solution of the model has this
// flask. Let A = sugar + start/feeds. Then t - lag, times ln 2/double, is
// ln(N/N0) + (half/A) (ln(N/N0) - ln(s/s0)).
func exactMinute(c culture, f flask) float64 {
	a := c.half / (c.sugar + c.start/c.feeds)
	cells, sugar := math.Log(f.cells/c.start), math.Log(f.sugar/c.sugar)
	return float64(c.lag) + c.double/math.Ln2*(cells+a*(cells-sugar))
}

// The steps of one second follow the exact solution until 1 part in 1,000 of
// the glucose is left. Steps of half a second are off by half as much.
func TestExactSolution(t *testing.T) {
	worst := func(steps int) float64 {
		off := 0.0
		for minute, f := range usual.grow(12*60, steps) {
			if minute >= usual.lag && f.sugar >= usual.sugar/1000 {
				off = max(off, math.Abs(exactMinute(usual, f)-float64(minute)))
			}
		}
		return off
	}
	one, half := worst(60), worst(120)
	t.Logf("steps of 1 second are off by at most %.2g minutes, of half a second by %.2g", one, half)
	if one > 0.05 || math.Abs(one/half-2) > 0.1 {
		t.Errorf("the steps are off by %g and %g minutes, want below 0.05 and half of it", one, half)
	}
}

// Twice the glucose gives twice the new cells and one more doubling time, and
// hardly changes the speed.
func TestFoodSetsTheCrop(t *testing.T) {
	c := usual
	c.sugar *= 2
	a, b := usual.grow(24*60, 60), c.grow(24*60, 60)
	one, two := a[len(a)-1].cells-usual.start, b[len(b)-1].cells-c.start
	if math.Abs(two/one-2) > 1e-9 {
		t.Errorf("new cells %g and %g, want twice as many", one, two)
	}
	later := firstBelow(b, c.sugar/2) - firstBelow(a, usual.sugar/2)
	if later < 58 || later > 62 {
		t.Errorf("half of twice the glucose lasts %d minutes more, want about one doubling time of 60", later)
	}
}

func TestLag(t *testing.T) {
	day := usual.grow(120, 60)
	if day[60].cells != usual.start || day[61].cells <= usual.start {
		t.Errorf("cells after 60 and 61 minutes: %g and %g, want growth after minute 60", day[60].cells, day[61].cells)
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
	if got := strings.Count(string(table), "\n"); got != 75 {
		t.Errorf("table.csv has %d lines, want 75", got)
	}
	for _, args := range [][]string{{"-double", "0"}, {"-double", "NaN"}, {"-hours", "0"}, {"-sugar", "0"}, {"-half", "0"}, {"-start", "0"}, {"-feeds", "0"}, {"-lag", "9999"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
	for _, args := range [][]string{{"-hours", "1"}, {"-hours", "4"}, {"-sugar", "0.001"}, {"-lag", "720"}} {
		if err := run(args, &b); err != nil {
			t.Errorf("%v: %v", args, err)
		}
	}
}
