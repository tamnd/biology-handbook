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

var standard = reaction{k1: 1, kback: 15, kcat: 5, enzyme: 1, substrate: 100}

// The total enzyme stays the same, and so does the total of substrate, complex
// and product. The solver makes errors in each amount, but they cancel in the
// totals, so only rounding is left. A number has about 16 digits. The test
// looks at each step of up to 100,000 and permits 1e-11 of the total.
func TestTotalsStayTheSame(t *testing.T) {
	for _, r := range []reaction{
		standard,
		{1, 0, 5, 1, 20},      // no way back
		{1, 15, 5, 100, 20},   // more enzyme than substrate
		{50, 1000, 200, 2, 8}, // a fast enzyme
		{0.01, 0.1, 0.02, 3, 3},
	} {
		n := int(math.Min(100000, r.steps(60)))
		seconds := float64(n) / r.steps(1)
		points := r.follow(seconds, n)
		worst := r.drift(points)
		t.Logf("%+v: %d steps in %.3g s, the totals drift by at most %.1e", r, n, seconds, worst)
		if worst > 1e-11 {
			t.Errorf("%+v: the totals drift by %g", r, worst)
		}
		for _, p := range points {
			for _, y := range p.Y {
				if y < -1e-12*r.substrate {
					t.Fatalf("%+v: an amount is %g at %g s", r, y, p.T)
				}
			}
		}
	}
}

// Worked by hand: Km = (15 + 5)/1 = 20 µM and Vmax = 5 for each second times
// 1 µM = 5 µM/s. When the substrate equals Km, the law gives 5 times 20/40 =
// 2.5 µM/s, half of Vmax.
func TestByHand(t *testing.T) {
	if standard.km() != 20 || standard.vmax() != 5 || standard.law(20) != 2.5 {
		t.Errorf("Km %g, Vmax %g, rate at 20 µM %g; want 20, 5 and 2.5", standard.km(), standard.vmax(), standard.law(20))
	}
}

// At the moment when the complex stops growing, the law is exact for the free
// substrate of that moment, for each amount of enzyme. The program finds
// the moment on a straight line inside one step, so the limit is 1e-3. With the
// enzyme at 1/10,000 of Km, the free substrate is also the substrate that was
// put in, within 1e-3.
func TestLawAtThePeak(t *testing.T) {
	for _, enzyme := range []float64{0.002, 1, 20, 200} {
		for _, substrate := range []float64{2, 20, 200} {
			r := standard
			r.enzyme, r.substrate = enzyme, substrate
			rate, s := r.steady()
			t.Logf("enzyme %g, substrate %g: rate %.5g, law with the free substrate %.5g, with the total %.5g", enzyme, substrate, rate, r.law(s), r.law(substrate))
			if math.Abs(rate/r.law(s)-1) > 1e-3 {
				t.Errorf("enzyme %g, substrate %g: the rate is %g, and the law gives %g", enzyme, substrate, rate, r.law(s))
			}
			if enzyme == 0.002 && math.Abs(rate/r.law(substrate)-1) > 1e-3 {
				t.Errorf("little enzyme, substrate %g: the rate is %g, and the law gives %g", substrate, rate, r.law(substrate))
			}
		}
	}
}

// With little enzyme the whole course follows the law. The law then has an
// exact solution: the time in which the substrate falls from s0 to s is
// (s0 - s + Km ln(s0/s))/Vmax. The free substrate is a little ahead of this
// time, because the complex holds E s/(Km + s) of it. At the speed of the law,
// kcat E s/(Km + s), this amount is worth 1/kcat = 0.2 s, whatever s is. The
// time in which the complex forms works the other way and is shorter. So the
// two times may differ by at most 0.2 s.
func TestCourseWithLittleEnzyme(t *testing.T) {
	r := reaction{k1: 1, kback: 15, kcat: 5, enzyme: 0.002, substrate: 20}
	worst, left := 0.0, 0.0
	for _, p := range r.follow(3000, 60)[1:] {
		s := p.Y[freeS]
		want := (r.substrate - s + r.km()*math.Log(r.substrate/s)) / r.vmax()
		worst, left = math.Max(worst, math.Abs(p.T-want)), s
		if math.Abs(p.T-want) > 1/r.kcat {
			t.Errorf("%g µM of substrate are left at %g s, and the law says %g s", s, p.T, want)
		}
	}
	t.Logf("the substrate falls from 20 to %.3g µM in 3000 s, and the times differ by at most %.3f s", left, worst)
}

// Half the step gives almost the same course, so the step is short enough. The
// rule has order 4, and the amounts may differ by 1e-6 of the substrate.
func TestShorterSteps(t *testing.T) {
	const n = 60 * 1210
	a := standard.follow(60, n)
	b := ode.Solve(standard.change, 0, []float64{1, 100, 0, 0}, 60, 2*n)
	worst := 0.0
	for i, p := range a {
		for j := range p.Y {
			worst = math.Max(worst, math.Abs(p.Y[j]-b[2*i].Y[j])/standard.substrate)
		}
	}
	t.Logf("the courses differ by at most %.1e of the substrate", worst)
	if worst > 1e-6 {
		t.Errorf("the courses differ by %g of the substrate", worst)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"course.csv": 303, "start.csv": 103, "rates.csv": 10, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-k1", "0"}, {"-kback", "-1"}, {"-enzyme", "NaN"}, {"-substrate", "1e6", "-seconds", "1e6"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
