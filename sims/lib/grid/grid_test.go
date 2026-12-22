package grid

import (
	"math"
	"testing"
)

// waveError starts with 1 + cos(pi x) on a line of n boxes from 0 to 1 (times
// cos(pi y) on a square), with a loss at the rate 2. The exact solution at the
// time t is
//
//	exp(-2t) (1 + cos(pi x) exp(-n D pi*pi t)),
//
// in n dimensions: the wave dies out, and it fits a border that nothing crosses.
// The function returns the largest error at t = 0.05 with D = 1.
func waveError(n, dim int) float64 {
	g := Grid{NX: n, NY: 1, H: 1 / float64(n)}
	if dim == 2 {
		g.NY = n
	}
	const d, loss, end = 1.0, 2.0, 0.05
	exact := func(x, y int, t float64) float64 {
		c := math.Cos(math.Pi * (float64(x) + 0.5) * g.H)
		if dim == 2 {
			c *= math.Cos(math.Pi * (float64(y) + 0.5) * g.H)
		}
		return math.Exp(-loss*t) * (1 + c*math.Exp(-float64(dim)*d*math.Pi*math.Pi*t))
	}
	u := make([]float64, g.NX*g.NY)
	for y := range g.NY {
		for x := range g.NX {
			u[g.Index(x, y)] = exact(x, y, 0)
		}
	}
	steps := int(math.Ceil(end / (0.8 * g.MaxStep(d))))
	for range steps {
		old := u
		u = g.Step(old, d, end/float64(steps), func(i int) float64 { return -loss * old[i] })
	}
	worst := 0.0
	for y := range g.NY {
		for x := range g.NX {
			worst = math.Max(worst, math.Abs(u[g.Index(x, y)]-exact(x, y, end)))
		}
	}
	return worst
}

// Diffusion with decay against the exact solution, on a line and on a square.
// The error is below 1 in 1000 with 40 boxes, and boxes of half the size leave a
// quarter of it.
func TestWaveDiesOut(t *testing.T) {
	for dim := 1; dim <= 2; dim++ {
		coarse, fine := waveError(20, dim), waveError(40, dim)
		if fine > 1e-3 {
			t.Errorf("dim %d: error %g with 40 boxes", dim, fine)
		}
		if order := math.Log2(coarse / fine); order < 1.8 || order > 2.2 {
			t.Errorf("dim %d: order %.2f, want 2 within 0.2", dim, order)
		}
	}
}

// All the substance starts in the middle box. As long as it does not reach the
// border, the total stays 1 and the mean square distance is 2nDt, to round-off:
// the grid is the random walk of package walk, with chances in place of
// molecules.
func TestPointSpreadsAs2nDt(t *testing.T) {
	const h, d, steps = 0.5, 3.0, 40
	for dim := 1; dim <= 2; dim++ {
		g := Grid{NX: 101, NY: 1, H: h}
		if dim == 2 {
			g.NY = 101
		}
		cx, cy := g.NX/2, g.NY/2
		u := make([]float64, g.NX*g.NY)
		u[g.Index(cx, cy)] = 1
		dt := 0.7 * g.MaxStep(d)
		for range steps {
			u = g.Step(u, d, dt, nil)
		}
		total, square := 0.0, 0.0
		for y := range g.NY {
			for x := range g.NX {
				c := u[g.Index(x, y)]
				total += c
				square += c * h * h * float64((x-cx)*(x-cx)+(y-cy)*(y-cy))
			}
		}
		if math.Abs(total-1) > 1e-12 {
			t.Errorf("dim %d: the total is %g, want 1", dim, total)
		}
		if want := 2 * float64(dim) * d * dt * steps; math.Abs(square/want-1) > 1e-10 {
			t.Errorf("dim %d: mean square distance %g, want %g", dim, square, want)
		}
	}
}

// At the longest stable step an uneven start still becomes even: the total stays
// the same and no box goes below zero.
func TestLongestStepIsStable(t *testing.T) {
	g := Grid{NX: 9, NY: 7, H: 1}
	u := make([]float64, g.NX*g.NY)
	u[g.Index(2, 3)], u[g.Index(0, 0)] = 40, 23
	for range 3000 {
		u = g.Step(u, 1, g.MaxStep(1), nil)
		for i, c := range u {
			if c < -1e-12 {
				t.Fatalf("box %d has %g", i, c)
			}
		}
	}
	for i, c := range u {
		if math.Abs(c-1) > 1e-6 {
			t.Errorf("box %d has %g at the end, want 1", i, c)
		}
	}
}

func TestTooLongStepIsRefused(t *testing.T) {
	defer func() {
		if recover() == nil {
			t.Error("a step above MaxStep was taken")
		}
	}()
	g := Grid{NX: 5, NY: 1, H: 1}
	g.Step(make([]float64, 5), 1, 1.01*g.MaxStep(1), nil)
}
