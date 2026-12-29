package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

// The model has no chance in it, so each test makes one run for each case.

var standard = town{beta: 0.5, gamma: 0.25, infected: 1e-4}

// The final share of the run agrees with the exact equation for its start
// within 1e-6, for R0 from 0.5 to 5, with and without immune people.
func TestFinalShare(t *testing.T) {
	for _, r0 := range []float64{0.5, 0.9, 1, 1.1, 1.5, 2, 3, 5} {
		for _, immune := range []float64{0, 0.3} {
			for _, first := range []float64{1e-4, 0.05} {
				c := town{r0 * 0.25, 0.25, first, immune}
				o, err := c.outcome()
				if err != nil {
					t.Fatal(err)
				}
				if want := c.finalFromStart(); math.Abs(o.infected-want) > 1e-6 {
					t.Errorf("%+v: the final share is %.8f, want %.8f", c, o.infected, want)
				}
			}
		}
	}
}

// With fewer and fewer people infected at the start, the final share goes to
// the solution of z = 1 - exp(-R0 z). For R0 = 2 this is 0.7968. The difference
// is at most a few times the share at the start.
func TestFewAtTheStart(t *testing.T) {
	if z := finalShare(2); math.Abs(z-0.7968121) > 1e-7 || math.Abs(z-(1-math.Exp(-2*z))) > 1e-12 {
		t.Errorf("for R0 = 2 the final share is %.8f, want 0.7968121", z)
	}
	for _, first := range []float64{1e-3, 1e-4, 1e-5} {
		c := standard
		c.infected = first
		o, err := c.outcome()
		if err != nil {
			t.Fatal(err)
		}
		t.Logf("a share of %g at the start: the final share is %.6f", first, o.infected)
		if d := o.infected - finalShare(2); d < 0 || d > 2*first {
			t.Errorf("a share of %g at the start: the final share is off by %g", first, d)
		}
	}
}

// Above R0 = 1 there is a solution above zero, and at 1 or less there is none.
func TestThreshold(t *testing.T) {
	for _, r0 := range []float64{0.2, 0.99, 1} {
		if finalShare(r0) != 0 {
			t.Errorf("R0 = %g: the final share is %g, want 0", r0, finalShare(r0))
		}
		for i := 1; i <= 1000; i++ {
			if z := float64(i) / 1000; -math.Expm1(-r0*z) >= z {
				t.Errorf("R0 = %g: the equation has a solution near %g", r0, z)
			}
		}
	}
	for _, r0 := range []float64{1.001, 1.01, 1.5, 10} {
		if z := finalShare(r0); z <= 0 || math.Abs(z+math.Expm1(-r0*z)) > 1e-12 {
			t.Errorf("R0 = %g: %g does not solve the equation", r0, z)
		}
	}
	// Close to 1 the final share is about 2 (R0 - 1).
	if z := finalShare(1.001); math.Abs(z/0.002-1) > 0.01 {
		t.Errorf("for R0 = 1.001 the final share is %g, want about 0.002", z)
	}
}

// At the peak the susceptible share is 1/R0, and the infected share is
// i0 + s0 - (1 + ln(R0 s0))/R0. The program looks at whole steps, so the
// susceptible share may be off by one step, 1 in 100.
func TestPeak(t *testing.T) {
	for _, r0 := range []float64{1.5, 2, 5} {
		c := town{r0 * 0.25, 0.25, 1e-4, 0}
		o, err := c.outcome()
		if err != nil {
			t.Fatal(err)
		}
		want := 1 - (1+math.Log(r0*(1-c.infected)))/r0
		t.Logf("R0 = %g: peak %.5f, want %.5f, on day %.1f with a susceptible share of %.4f", r0, o.peak, want, o.peakDay, o.susceptibleAtPeak)
		if math.Abs(o.peak-want) > 1e-4 || math.Abs(o.susceptibleAtPeak*r0-1) > 0.02 {
			t.Errorf("R0 = %g: the peak is %g with a susceptible share of %g", r0, o.peak, o.susceptibleAtPeak)
		}
	}
}

// Nobody is lost: the three groups add up to all people within rounding, and
// no group goes below zero.
func TestTotal(t *testing.T) {
	for _, p := range ode.Solve(standard.change, 0, standard.start(), 1000, 20000) {
		if sum := p.Y[0] + p.Y[1] + p.Y[2]; math.Abs(sum-1) > 1e-12 || p.Y[0] < 0 || p.Y[1] < 0 {
			t.Fatalf("day %g: the shares are %v", p.T, p.Y)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"course.csv": 243, "final.csv": 15, "immune.csv": 17, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-beta", "0"}, {"-gamma", "-1"}, {"-infected", "NaN"}, {"-infected", "20000"}, {"-immune", "1"}, {"-days", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
