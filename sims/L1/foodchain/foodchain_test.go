package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The tests have no chance in them.
var chains = []chain{
	{20000.0 / 365, []float64{0.1, 0.1, 0.1}, 0.3, []float64{365, 365, 1095, 3650}, 1095},
	{100, []float64{0.05, 0.2, 0.13, 0.3}, 0.5, []float64{3, 60, 400, 900, 200}, 30},
	{7, []float64{0.4}, 0.6, []float64{1, 1}, 1},
	{50, nil, 0, []float64{500}, 40},
}

func (c chain) after(days int) state {
	s := c.empty()
	for range days {
		c.day(&s)
	}
	return s
}

// What the plants have built is heat, dead matter or living stock at the end of
// each day, within 1 part in 10^11.
func TestBooks(t *testing.T) {
	for i, c := range chains {
		s := c.empty()
		for d := range 20000 {
			c.day(&s)
			if made := c.made * float64(d+1); math.Abs(s.total()-made) > 1e-11*made*math.Sqrt(float64(d+1)) {
				t.Fatalf("chain %d, day %d: %g kJ in the books, want %g", i, d+1, s.total(), made)
			}
		}
	}
}

// With powers of two the computer has no rounding error for some days, and the
// books agree to the last bit.
func TestBooksExactly(t *testing.T) {
	c := chain{1024, []float64{0.25, 0.125}, 0.5, []float64{2, 4, 8}, 4}
	s := c.empty()
	for d := range 8 {
		c.day(&s)
		if s.total() != 1024*float64(d+1) {
			t.Errorf("day %d: %v kJ in the books", d+1, s.total())
		}
	}
}

// At rest step n builds the product of the efficiencies below it, holds what it
// builds in a day times the mean life, and as much energy leaves as heat each
// day as the plants build. With one efficiency e, step n gets e^(n-1).
func TestAtRest(t *testing.T) {
	for i, c := range chains {
		s := c.after(200000)
		next := s.copy()
		c.day(&next)
		product := 1.0
		for n := range c.life {
			if n > 0 {
				product *= c.pass[n-1]
			}
			built := next.built[n] - s.built[n]
			if math.Abs(built/(c.made*product)-1) > 1e-6 || math.Abs(s.stock[n]/(c.made*product*c.life[n])-1) > 1e-9 {
				t.Errorf("chain %d, step %d: builds %g and holds %g, want %g and %g", i, n+1, built, s.stock[n], c.made*product, c.made*product*c.life[n])
			}
		}
		if heat := next.heatEaters + next.heatDecayed - s.heatEaters - s.heatDecayed; math.Abs(heat/c.made-1) > 1e-6 {
			t.Errorf("chain %d: %g kJ of heat on a day, want %g", i, heat, c.made)
		}
	}
	for n, share := range chains[0].shares() {
		if math.Abs(share-math.Pow(0.1, float64(n))) > 1e-15 {
			t.Errorf("step %d gets the share %g", n+1, share)
		}
	}
}

// The stock of the plants has a closed form: made x L (1 - (1 - 1/L)^days).
func TestPlants(t *testing.T) {
	c := chains[0]
	for _, days := range []int{1, 10, 365, 3000} {
		want := c.made * c.life[0] * (1 - math.Pow(1-1/c.life[0], float64(days)))
		if got := c.after(days).stock[0]; math.Abs(got/want-1) > 1e-10 {
			t.Errorf("after %d days the plants hold %g, want %g", days, got, want)
		}
	}
}

// Worked by hand: 100 kJ a day, efficiency 0.1, heat 0.3 and a mean life of 2
// days. On day 2 the plants lose 50 of their 100 kJ: 5 are built into the eater,
// 15 are heat and 30 are dead.
func TestTwoDaysByHand(t *testing.T) {
	s := chain{100, []float64{0.1}, 0.3, []float64{2, 2}, 10}.after(2)
	for _, c := range []struct{ got, want float64 }{{s.stock[0], 150}, {s.stock[1], 5}, {s.heatEaters, 15}, {s.dead, 30}, {s.heatDecayed, 0}} {
		if math.Abs(c.got-c.want) > 1e-12 {
			t.Errorf("%g, want %g", c.got, c.want)
		}
	}
}

// The stock can stand on its head and the flow cannot: with plants that live for
// 3 days the eaters hold more than the plants, and build less.
func TestPyramidOnItsHead(t *testing.T) {
	c := chain{5000.0 / 365, []float64{0.2}, 0.3, []float64{3, 60}, 30}
	s := c.after(5000)
	if ratio := s.stock[1] / s.stock[0]; math.Abs(ratio-4) > 1e-9 {
		t.Errorf("the eaters hold %g times the energy of the plants, want 4", ratio)
	}
	if share := c.shares()[1]; share != 0.2 {
		t.Errorf("the eaters build the share %g", share)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-years", "20", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"steps.csv": 6, "books.csv": 23, "days.csv": 12, "efficiency.csv": 7, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
		if again, _ := os.ReadFile(filepath.Join(dirs[1], name)); string(again) != string(data) {
			t.Errorf("%s: two runs differ", name)
		}
	}
	for _, args := range [][]string{{"-life", "365"}, {"-efficiency", "0.1,0.2,0.05"}} {
		if err := run(args, &b); err != nil {
			t.Errorf("%v: %v", args, err)
		}
	}
	for _, args := range [][]string{{"-made", "0"}, {"-efficiency", "0.8"}, {"-efficiency", "0.1,0.1"}, {"-efficiency", "x"}, {"-heat", "NaN"}, {"-life", "0.5,3"}, {"-dead", "0"}, {"-years", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
