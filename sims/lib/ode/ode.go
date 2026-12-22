// Package ode solves dy/dt = f(t, y): the equations of growth, of reactions
// and of populations. It has the classical Runge-Kutta rule with a fixed step,
// and the same rule with a step that adapts to the error.
//
// There is no chance in this package, so it has no seed.
package ode

import (
	"fmt"
	"math"
)

// Func gives the rate of change dy/dt at the time t and the state y. It must
// return a new slice and must not change y.
type Func func(t float64, y []float64) []float64

// Point is the state Y at the time T.
type Point struct {
	T float64
	Y []float64
}

// Step moves y from t to t+h with the classical Runge-Kutta rule of order 4.
// It looks at the slope four times: at the start, twice in the middle and at
// the end. The error of one step is proportional to h to the power 5.
func Step(f Func, t float64, y []float64, h float64) []float64 {
	k1 := f(t, y)
	k2 := f(t+h/2, along(y, h/2, k1))
	k3 := f(t+h/2, along(y, h/2, k2))
	k4 := f(t+h, along(y, h, k3))
	next := make([]float64, len(y))
	for i := range y {
		next[i] = y[i] + h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i])
	}
	return next
}

// along returns y + h*k, the state after a straight move along the slope k.
func along(y []float64, h float64, k []float64) []float64 {
	z := make([]float64, len(y))
	for i := range y {
		z[i] = y[i] + h*k[i]
	}
	return z
}

// Solve goes from t0 to t1 in n equal steps and returns all n+1 points, with
// the start.
func Solve(f Func, t0 float64, y []float64, t1 float64, n int) []Point {
	h := (t1 - t0) / float64(n)
	points := []Point{{t0, y}}
	for i := range n {
		y = Step(f, t0+float64(i)*h, y, h)
		points = append(points, Point{t0 + float64(i+1)*h, y})
	}
	return points
}

// Adaptive goes from t0 to a later time t1 and picks its own steps, so that
// the estimated error of each step is at most tol in each number of y.
//
// It takes each step two times: once whole, and once as two halves. The halves
// have about 1/16 of the error of the whole step, so 1/15 of the difference
// estimates the error of the halves. If the error is too large, the step is
// thrown away and tried again with a smaller h. If it is small, the next step
// is larger.
//
// The tolerance holds for each step. The error at the end can be larger,
// because the errors of the steps add up.
func Adaptive(f Func, t0 float64, y []float64, t1, tol float64) ([]Point, error) {
	t, h := t0, (t1-t0)/100
	points := []Point{{t, y}}
	for t < t1 {
		last := t+h >= t1
		if last {
			h = t1 - t
		}
		if t+h/2 == t {
			return points, fmt.Errorf("ode: the step is too small at t = %g", t)
		}
		whole := Step(f, t, y, h)
		half := Step(f, t+h/2, Step(f, t, y, h/2), h/2)

		worst := 0.0
		for i := range y {
			worst = math.Max(worst, math.Abs(half[i]-whole[i])/15)
		}
		if math.IsNaN(worst) || math.IsInf(worst, 0) {
			h /= 5
			continue
		}
		if worst <= tol {
			t += h
			if last {
				t = t1
			}
			y = half
			points = append(points, Point{t, y})
		}
		// The error of a step goes as h to the power 5, so this h would just
		// meet tol. The factor 0.9 is for safety.
		grow := 5.0
		if worst > 0 {
			grow = 0.9 * math.Pow(tol/worst, 0.2)
		}
		h *= min(5, max(0.2, grow))
	}
	return points, nil
}
