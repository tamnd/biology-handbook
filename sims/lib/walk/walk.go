// Package walk moves molecules at random on a grid of points: the random walk,
// the simplest model of diffusion, in 1, 2 or 3 dimensions.
//
// At each tick a molecule goes one step along one axis, forward or back. Each
// of the 2n directions has the same chance. After s steps the mean of the
// square of the distance from the start is exactly s, in any number of
// dimensions. If a step has the length a and takes the time tau, this is the
// law of diffusion: the mean square displacement (MSD) at the time t is 2nDt
// with D = a*a / (2 n tau).
//
// The model leaves out walls, obstacles, currents and binding, and the
// molecules do not meet. The caller makes the source of random numbers, with a
// fixed seed, so each run gives the same result.
package walk

import (
	"math"
	"math/rand/v2"
)

// Point is a place on the grid, counted in steps from the start. A walk in 1 or
// 2 dimensions leaves the other numbers at zero.
type Point [3]int

// Square is the square of the distance from the start, in square steps.
func (p Point) Square() int { return p[0]*p[0] + p[1]*p[1] + p[2]*p[2] }

// Step moves the point one step in one of the 2*dim directions.
func (p *Point) Step(rng *rand.Rand, dim int) {
	k := rng.IntN(2 * dim) // a number from 0 to 2*dim-1
	p[k/2] += 1 - 2*(k%2)  // the axis k/2; an even k goes forward, an odd k back
}

// MeanSquare lets many walkers make the given number of steps. It returns the
// mean square displacement after 0, 1, 2, ... steps, in square steps.
func MeanSquare(rng *rand.Rand, dim, steps, walkers int) []float64 {
	msd := make([]float64, steps+1)
	for range walkers {
		var p Point
		for s := 1; s <= steps; s++ {
			p.Step(rng, dim)
			msd[s] += float64(p.Square())
		}
	}
	for s := range msd {
		msd[s] /= float64(walkers)
	}
	return msd
}

// Escape lets one walker go until it is at the distance r or more from the
// start. It returns the number of steps and the square of the last distance.
//
// The means of the two numbers are equal, because the mean square displacement
// grows by one with each step. So the mean number of steps is r*r in 1
// dimension, and between r*r and (r+1)*(r+1) in 2 and 3.
func Escape(rng *rand.Rand, dim, r int) (steps, square int) {
	var p Point
	for p.Square() < r*r {
		p.Step(rng, dim)
		steps++
	}
	return steps, p.Square()
}

// StepTime is the time of one step of length a, for molecules with the
// diffusion coefficient d.
func StepTime(dim int, a, d float64) float64 { return a * a / (2 * float64(dim) * d) }

// CrossTime is the time t = L*L / (2nD) at which the mean square displacement
// is L*L.
func CrossTime(dim int, l, d float64) float64 { return l * l / (2 * float64(dim) * d) }

// Mean returns the mean of the numbers x and its standard error: the size of
// the error that chance leaves in the mean.
func Mean(x []float64) (mean, se float64) {
	n, sum := float64(len(x)), 0.0
	for _, v := range x {
		sum += v
	}
	mean = sum / n
	sum = 0
	for _, v := range x {
		sum += (v - mean) * (v - mean)
	}
	return mean, math.Sqrt(sum / (n - 1) / n)
}
