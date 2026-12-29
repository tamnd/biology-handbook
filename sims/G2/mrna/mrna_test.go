package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"sync"
	"testing"
)

// The tests of chance use a fixed seed and a limit of 4 standard errors. A
// correct program goes over the limit in one check with a chance of about 1 in
// 16,000.
const cells = 10000

func standard() setup {
	return setup{synthesis: 1.73, decay: math.Ln2 / 2, closes: 30, end: 50, cells: cells, seed: 20270101}
}

// usual is the outcome of the standard cells. Several tests look at it.
var usual = sync.OnceValue(func() outcome { return simulate(standard()) })

// near fails the test when got is more than 4 standard errors from want.
func near(t *testing.T, what string, got, want, standardError float64) {
	t.Helper()
	if !(math.Abs(got-want) <= 4*standardError) {
		t.Errorf("%s: %g, want %g within 4 times %g", what, got, want, standardError)
	}
}

// Three genes of different speed. When each has been open for 15 half-lives,
// the mean number of copies is the synthesis over the decay constant. Synthesis
// and decay by chance give a Poisson law, so the variance equals the mean. The
// share of cells with no copy is then exp(-s/k).
func TestSteadyLevel(t *testing.T) {
	for _, c := range []struct {
		synthesis, halflife float64
		closes              int
	}{{1.73, 2, 30}, {0.346, 10, 150}, {0.1, 1, 15}} {
		s := setup{c.synthesis, math.Ln2 / c.halflife, c.closes, c.closes + 1, cells, 20270101}
		o, want := simulate(s), s.synthesis/s.decay
		near(t, "steady level", o.mean[c.closes], want, math.Sqrt(want/cells))
		near(t, "variance", o.variance[c.closes], want, math.Sqrt((want+2*want*want)/cells))
		p := math.Exp(-want)
		near(t, "cells with no copy", o.empty[c.closes], p, math.Sqrt(p*(1-p)/cells))
	}
}

// When the gene closes, half of the copies are gone after ln 2/k. Many of them
// are old by then, and this does not matter: an old copy has the same chance to
// be destroyed as a new one. The middle of
// n waiting times has the standard error 1/(k sqrt(n)).
func TestHalfLife(t *testing.T) {
	for _, halflife := range []float64{1, 2, 10} {
		s := standard()
		s.decay = math.Ln2 / halflife
		o := simulate(s)
		near(t, "half-life", o.halfGone, halflife, 1/(s.decay*math.Sqrt(float64(o.atClosing))))
	}
}

// Halving goes on: 1, 2, 3 and 4 half-lives after the closing, 1/2, 1/4, 1/8
// and 1/16 of the copies are left.
func TestEachHalfLifeTakesHalf(t *testing.T) {
	s, o := standard(), usual()
	n := float64(o.atClosing)
	for i := 1; i <= 4; i++ {
		p := math.Pow(0.5, float64(i))
		near(t, "share left", o.mean[s.closes+2*i]*cells/n, p, math.Sqrt(p*(1-p)/n))
	}
}

// The mean life of a copy is 1/k, and it is longer than the half-life. In 30
// minutes a cell makes 30 times s copies on the mean.
func TestLifeOfACopy(t *testing.T) {
	s, o := standard(), usual()
	n := float64(len(o.ages))
	near(t, "mean age", average(o.ages), 1/s.decay, 1/(s.decay*math.Sqrt(n)))
	near(t, "middle age", middle(o.ages), 2, 1/(s.decay*math.Sqrt(n)))
	near(t, "copies made in a cell", n/cells, s.synthesis*float64(s.closes), math.Sqrt(s.synthesis*float64(s.closes)/cells))
}

// The mean of the cells follows the formula at each minute, while the gene is
// open and after it has closed.
func TestCourse(t *testing.T) {
	s, o := standard(), usual()
	for minute := 1; minute <= s.end; minute++ {
		want := s.level(float64(minute))
		near(t, "level", o.mean[minute], want, math.Sqrt(want/cells))
	}
	if o.mean[0] != 0 {
		t.Errorf("%g copies at the start", o.mean[0])
	}
}

// Worked by hand: s = 1.73 and a half-life of 2 minutes give 4.992 copies. After
// one half-life half of the steady level is there, and 5 half-lives after the
// closing 1/32 of it is left.
func TestFormula(t *testing.T) {
	s := standard()
	s.closes, s.end = 200, 300
	for _, c := range []struct{ minute, want float64 }{{200, 4.9917}, {2, 4.9917 / 2}, {4, 4.9917 * 3 / 4}, {210, 4.9917 / 32}} {
		if got := s.level(c.minute); math.Abs(got-c.want) > 1e-4 {
			t.Errorf("minute %g: %g, want %g", c.minute, got, c.want)
		}
	}
}

func TestOutput(t *testing.T) {
	var screen strings.Builder
	folder := t.TempDir()
	if err := run([]string{"-cells", "200", "-out", folder}, &screen); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"result.txt", "course.csv", "copies.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(folder, name)); err != nil {
			t.Error(err)
		}
	}
	first := screen.String()
	screen.Reset()
	if err := run([]string{"-cells", "200"}, &screen); err != nil || screen.String() != first {
		t.Errorf("a second run with the same seed gives another result, %v", err)
	}
}

func TestBadFlags(t *testing.T) {
	var screen strings.Builder
	for _, args := range [][]string{{"-synthesis", "0"}, {"-halflife", "0"}, {"-halflife", "NaN"}, {"-synthesis", "Inf"}, {"-close", "0"},
		{"-end", "30"}, {"-end", "2000"}, {"-cells", "5"}, {"-synthesis", "1e9"}} {
		if err := run(args, &screen); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
