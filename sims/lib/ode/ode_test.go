package ode

import (
	"math"
	"testing"
)

// logistic is the growth dN/dt = r N (1 - N/K) with r = 1.5 and K = 10.
func logistic(_ float64, y []float64) []float64 {
	return []float64{1.5 * y[0] * (1 - y[0]/10)}
}

// logisticExact is its solution from N = 0.1 at t = 0.
func logisticExact(t float64) float64 {
	return 10 / (1 + 99*math.Exp(-1.5*t))
}

func end(p []Point) Point { return p[len(p)-1] }

// The logistic curve has an exact solution. With 200 steps the largest error
// on the whole curve is below 1e-6.
func TestSolveLogistic(t *testing.T) {
	for _, p := range Solve(logistic, 0, []float64{0.1}, 8, 200) {
		if e := math.Abs(p.Y[0] - logisticExact(p.T)); e > 1e-6 {
			t.Fatalf("t = %g: error %g", p.T, e)
		}
	}
}

// The rule has order 4: half the step gives 1/16 of the error.
func TestOrder(t *testing.T) {
	e := func(n int) float64 {
		return math.Abs(end(Solve(logistic, 0, []float64{0.1}, 4, n)).Y[0] - logisticExact(4))
	}
	for _, n := range []int{80, 160} {
		if order := math.Log2(e(n) / e(2*n)); order < 3.8 || order > 4.2 {
			t.Errorf("n = %d: order %.3f, want 4 within 0.2", n, order)
		}
	}
}

// The predators and prey of Lotka and Volterra go round a closed curve, on
// which x - ln x + y - ln y is constant.
func TestLotkaVolterraConstant(t *testing.T) {
	f := func(_ float64, y []float64) []float64 {
		return []float64{y[0] * (1 - y[1]), y[1] * (y[0] - 1)}
	}
	constant := func(y []float64) float64 { return y[0] - math.Log(y[0]) + y[1] - math.Log(y[1]) }
	start := []float64{0.5, 0.5}
	points, err := Adaptive(f, 0, start, 50, 1e-9)
	if err != nil {
		t.Fatal(err)
	}
	for _, p := range points {
		if d := math.Abs(constant(p.Y) - constant(start)); d > 1e-6 {
			t.Fatalf("t = %g: the constant moved by %g", p.T, d)
		}
	}
}

// The adaptive solver ends at t1 exactly, and its error on the whole curve stays
// within a bound. Each step adds an error of at most about tol. An error made at
// the start, where N = 0.1, then grows with the curve. By the exact solution it
// becomes 25.3 times as large, near N = 5, and shrinks after that. So the bound
// is 26 tol for each step.
//
// A tolerance 100 times smaller must also make the error at least 20 times
// smaller. The theory says 40 to 100 times.
func TestAdaptiveLogistic(t *testing.T) {
	last := math.Inf(1)
	for _, tol := range []float64{1e-4, 1e-6, 1e-8} {
		points, err := Adaptive(logistic, 0, []float64{0.1}, 8, tol)
		if err != nil {
			t.Fatal(err)
		}
		if end(points).T != 8 {
			t.Errorf("tol %g: the last time is %g, want 8", tol, end(points).T)
		}
		worst := 0.0
		for _, p := range points {
			worst = math.Max(worst, math.Abs(p.Y[0]-logisticExact(p.T)))
		}
		if bound := 26 * tol * float64(len(points)-1); worst > bound || worst > last/20 {
			t.Errorf("tol %g: error %g, bound %g, the error before %g", tol, worst, bound, last)
		}
		last = worst
	}
}

// A fast reaction next to a slow one: the steps are short at the start, while
// the fast part dies out, and longer later.
func TestAdaptiveChangesTheStep(t *testing.T) {
	f := func(_ float64, y []float64) []float64 {
		return []float64{-100 * y[0], -y[1]}
	}
	points, err := Adaptive(f, 0, []float64{1, 1}, 1, 1e-6)
	if err != nil {
		t.Fatal(err)
	}
	first, longest := points[1].T, 0.0
	for i := 1; i < len(points); i++ {
		longest = math.Max(longest, points[i].T-points[i-1].T)
	}
	if longest < 3*first {
		t.Errorf("first step %g, longest step %g", first, longest)
	}
	if e := math.Abs(end(points).Y[1] - math.Exp(-1)); e > 1e-5 {
		t.Errorf("error %g in the slow part", e)
	}
}

// The solution of dy/dt = y*y from y = 1 goes to infinity at t = 1. The solver
// must stop with an error and not run on.
func TestAdaptiveStopsAtASingularity(t *testing.T) {
	f := func(_ float64, y []float64) []float64 { return []float64{y[0] * y[0]} }
	if _, err := Adaptive(f, 0, []float64{1}, 2, 1e-6); err == nil {
		t.Error("no error for a solution that goes to infinity")
	}
}
