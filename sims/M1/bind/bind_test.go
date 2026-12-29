package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it. A result may be off by the rounding of a few
// steps, 1e-12 of its value.
const rounding = 1e-12

func off(got, want float64) float64 { return math.Abs(got/want - 1) }

// Worked by hand: 2 µM of protein, 3 µM of ligand and Kd = 2 µM. The equation
// is c*c - 7c + 6 = 0, or (c - 1)(c - 6) = 0. The root 6 is more than there is
// of either molecule, so the complex is 1 µM. Then 1 µM of protein and 2 µM of
// ligand are free, and 1 times 2 over 1 is 2 µM, which is Kd.
func TestByHand(t *testing.T) {
	if got := complex(2, 3, 2); off(got, 1) > rounding {
		t.Errorf("the complex is %g, want 1", got)
	}
}

// With little protein the curve is the hyperbola l/(Kd + l), and its half
// point is Kd. The bound ligand is at most p, so the free ligand is at most p
// below the total. The slope of the hyperbola is at most 1/Kd. So the two
// curves differ by at most p/Kd. The test takes 1,201 amounts of ligand.
func TestHyperbolaWithLittleProtein(t *testing.T) {
	for _, kd := range []float64{0.001, 1, 250} {
		for _, share := range []float64{1e-2, 1e-4, 1e-6, 1e-8} {
			p, worst := share*kd, 0.0
			for i := range 1201 {
				l := kd * math.Pow(10, float64(i)/200-3)
				worst = math.Max(worst, math.Abs(complex(p, l, kd)/p-hyperbola(l, kd)))
			}
			t.Logf("Kd %g, protein %g Kd: the curves differ by at most %.2g", kd, share, worst)
			if worst > share+rounding {
				t.Errorf("Kd %g, protein %g Kd: the curves differ by %g, more than %g", kd, share, worst, share)
			}
			// The half point, found on the curve and not from the formula.
			if l := search(p, kd); off(l, kd) > share {
				t.Errorf("Kd %g, protein %g Kd: half is bound at %g, want Kd", kd, share, l)
			}
		}
	}
}

// search finds the total ligand at which half of the protein is bound, by
// halving an interval on the curve.
func search(p, kd float64) float64 {
	low, high := 0.0, kd+p
	for range 200 {
		if middle := (low + high) / 2; complex(p, middle, kd) < p/2 {
			low = middle
		} else {
			high = middle
		}
	}
	return (low + high) / 2
}

// With more protein the half point moves to Kd + p/2.
func TestHalfPoint(t *testing.T) {
	for _, p := range []float64{0.001, 0.1, 1, 10, 1000} {
		got, want := search(p, 1), halfPoint(p, 1)
		t.Logf("protein %g, Kd 1: half is bound at %.6g", p, got)
		if off(got, want) > 1e-10 {
			t.Errorf("protein %g: half is bound at %g, want %g", p, got, want)
		}
	}
}

// The root lies between zero and the smaller total, the free amounts give Kd
// back, and there is no other root in that interval: the quadratic falls from
// its value at zero to the smaller total. The test takes 100,000 tubes with
// amounts between a millionth and a million, from one seed.
func TestTheRoot(t *testing.T) {
	rng := rand.New(rand.NewPCG(20270101, 1))
	amount := func() float64 { return math.Pow(10, 12*rng.Float64()-6) }
	for range 100000 {
		p, l, kd := amount(), amount(), amount()
		c, least := complex(p, l, kd), math.Min(p, l)
		if !(c > 0 && c <= least) {
			t.Fatalf("p %g, l %g, Kd %g: the complex is %g", p, l, kd, c)
		}
		// The equation itself: the sum of its parts is zero, compared with the
		// largest part.
		b := p + l + kd
		if e := math.Abs(c*c-b*c+p*l) / (p * l); e > rounding {
			t.Fatalf("p %g, l %g, Kd %g: the equation is off by %g", p, l, kd, e)
		}
		// The slope 2c - b stays below zero up to the smaller total.
		if 2*least-b >= 0 {
			t.Fatalf("p %g, l %g, Kd %g: the quadratic does not fall", p, l, kd)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"curves.csv": 243, "half.csv": 5, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-kd", "0"}, {"-protein", "-1"}, {"-ligand", "NaN"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
