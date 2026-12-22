package main

import (
	"bytes"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"testing"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// The mean crossing time is that of the law t = L*L/(2nD), in 1, 2 and 3
// dimensions and for each distance: the ratio is 1.
func TestCrossingTimeFollowsTheLaw(t *testing.T) {
	rng := source(1)
	for dim := 1; dim <= 3; dim++ {
		for _, r := range []int{5, 20, 40} {
			s := measure(rng, dim, r, 4000)
			if z := (s.Ratio() - 1) / s.RatioSE(); math.Abs(z) > limit {
				t.Errorf("dim %d, r = %d: ratio %.4f, %.1f standard errors from 1", dim, r, s.Ratio(), z)
			}
		}
	}
}

// Two times the length takes four times as long. The standard error of the
// quotient is the root of the sum of the squares of the two relative errors.
func TestTwiceTheLengthTakesFourTimesAsLong(t *testing.T) {
	a, b := measure(source(2), 1, 15, 8000), measure(source(3), 1, 30, 8000)
	got := b.Steps / a.Steps
	se := 4 * math.Hypot(a.StepsSE/a.Steps, b.StepsSE/b.Steps)
	if math.Abs(got-4) > limit*se {
		t.Errorf("the quotient is %.3f, want 4 with standard error %.3f", got, se)
	}
}

// The molecules differ much from each other. From wall to wall, the exact spread
// of the times is sqrt(2/3) = 0.816 of the mean for many steps. So half of the
// molecules are faster than the mean by a good part, and some are much slower.
func TestTimesDiffer(t *testing.T) {
	const walkers = 8000
	s := measure(source(4), 1, 40, walkers)
	spread := s.StepsSE * math.Sqrt(walkers) / s.Steps
	if math.Abs(spread-math.Sqrt(2.0/3)) > 0.05 {
		t.Errorf("the spread is %.3f of the mean, want 0.816 within 0.05", spread)
	}
	if s.Median > 0.85*s.Steps || s.Slowest5 < 2*s.Steps {
		t.Errorf("mean %g, median %g, slowest 5 per cent %g", s.Steps, s.Median, s.Slowest5)
	}
}

// The table against numbers worked out by hand.
func TestTable(t *testing.T) {
	one := Scale{Steps: 1, Square: 1}
	rows := table(one, one)
	if len(rows) != len(cells)*len(molecules) {
		t.Fatalf("%d rows", len(rows))
	}
	for _, r := range rows {
		if r.Wall != r.WallSim || r.Centre != r.CentreSim {
			t.Errorf("%s: a ratio of 1 changed the time", r.Cell.Name)
		}
		// From the centre is 12 times as fast: half the way, and 3 dimensions.
		if q := r.Wall / r.Centre; math.Abs(q-12) > 1e-9 {
			t.Errorf("%s: the quotient of the two times is %g, want 12", r.Cell.Name, q)
		}
	}
	// GFP along E. coli: 2*2/(2*7.7) = 0.2597 s.
	got := rows[1*len(molecules)+4]
	if got.Cell.Name != "E. coli, length" || math.Abs(got.Wall-0.2597) > 1e-4 {
		t.Errorf("%s: %g s, want 0.2597", got.Cell.Name, got.Wall)
	}
}

// The slope of points on an exact square law is 2.
func TestSlope(t *testing.T) {
	if got := slope([]Scale{{Steps: 9, Square: 9}, {Steps: 100, Square: 100}, {Steps: 625, Square: 625}}); math.Abs(got-2) > 1e-12 {
		t.Errorf("slope %g, want 2", got)
	}
}

// The command writes four files. The same seed gives the same files, and they
// are the files in the folder out.
func TestCommand(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, new(bytes.Buffer)); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"law.csv", "cells.csv", "msd.csv", "summary.json"} {
		got, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		want, err := os.ReadFile(filepath.Join("out", name))
		if err != nil {
			t.Fatal(err)
		}
		if !bytes.Equal(got, want) {
			t.Errorf("out/%s is not what the program writes; run the command in its first line again", name)
		}
	}
	if err := run([]string{"-walkers", "3"}, new(bytes.Buffer)); err == nil {
		t.Error("3 walkers were accepted")
	}
}
