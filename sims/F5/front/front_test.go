package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so each test makes one run for each case. The
// tests use r = 1 and D = 1, so the limit of the speed is 2.

var plain = species{r: 1, d: 1}

// speeds gives the speed over each unit of time.
func speeds(places []float64) []float64 {
	var v []float64
	for i := 1; i < len(places); i++ {
		v = append(v, places[i]-places[i-1])
	}
	return v
}

// The speed comes close to 2 sqrt(rD) from below. From the time 3 on it goes up,
// with 1e-4 allowed for the boxes, and stays below the limit. At the time 100 it
// is within 1 percent of it. From the time 20 on the gap to the limit is 3/(2t),
// as the slow approach says, within a tenth of the gap.
func TestSpeed(t *testing.T) {
	places, _, _ := plain.spread(100, 0.5, 100)
	v := speeds(places)
	for i := range v {
		at := float64(i) + 0.5
		if at > 3 && (v[i] <= v[i-1]-1e-4 || v[i] >= 2) {
			t.Errorf("at %g: the speed is %g after %g", at, v[i], v[i-1])
		}
		if at > 20 && math.Abs((2-v[i])/(2-plain.approach(at))-1) > 0.1 {
			t.Errorf("at %g: the speed is %g, and the slow approach says %g", at, v[i], plain.approach(at))
		}
		if i%10 == 9 {
			t.Logf("at %g: speed %.4f, slow approach %.4f", at, v[i], plain.approach(at))
		}
	}
	if v[99] < 1.98 {
		t.Errorf("at the end the speed is %g", v[99])
	}
}

// Boxes of half the length change the speed by less than 1 in 500, from the
// time 8 on. Before that the front is still forming.
func TestSmallerBoxes(t *testing.T) {
	a, _, _ := plain.spread(15, 0.5, 15)
	b, _, _ := plain.spread(15, 0.25, 15)
	x, y := speeds(a), speeds(b)
	t.Logf("the last speeds are %.5f and %.5f", x[14], y[14])
	for i := 8; i < 15; i++ {
		if math.Abs(x[i]/y[i]-1) > 2e-3 {
			t.Errorf("at %d: the speeds are %g and %g", i, x[i], y[i])
		}
	}
}

// Four times the diffusion makes the front exactly twice as fast. Four times
// the growth does the same in a quarter of the time.
func TestScaling(t *testing.T) {
	base, _, _ := plain.spread(10, 0.5, 10)
	wide, _, _ := species{1, 4}.spread(10, 0.5, 10)
	quick, _, _ := species{4, 1}.spread(2.5, 0.5, 10)
	for i := 1; i <= 10; i++ {
		if math.Abs(wide[i]/base[i]-2) > 1e-9 || math.Abs(quick[i]/base[i]-0.5) > 1e-9 {
			t.Errorf("look %d: the fronts are at %g, %g and %g", i, base[i], wide[i], quick[i])
		}
	}
}

// The density stays between 0 and the limit, falls along the coast, and is
// nothing at the far end.
func TestDensity(t *testing.T) {
	_, profiles, _ := plain.spread(30, 0.5, 6)
	for i, u := range profiles {
		for x := range u {
			if u[x] < 0 || u[x] > 1+1e-12 || (x > 0 && u[x] > u[x-1]+1e-12) {
				t.Fatalf("look %d, box %d: the density is %g", i, x, u[x])
			}
		}
		if end := u[len(u)-1]; end > 1e-12 {
			t.Errorf("look %d: the density at the far end is %g", i, end)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-years", "10", "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"profiles.csv": 0, "speed.csv": 52, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-r", "0"}, {"-d", "-1"}, {"-years", "NaN"}, {"-years", "1"}, {"-years", "1000"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
