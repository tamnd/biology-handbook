// Package grid lets a substance diffuse and react on a grid of square boxes: a
// signal in a tissue, food in a gel, or a pattern on a skin.
//
// In each step a box swaps some of its substance with each neighbour, in
// proportion to the difference of the two concentrations (the law of Fick).
// Nothing crosses the border. A reaction then adds or removes substance in each
// box.
//
// There is no chance in this package, so it has no seed. The rule is exact only
// for small boxes and short steps: the error falls as the square of the box when
// the step is a fixed share of MaxStep.
package grid

import "fmt"

// Grid is NX by NY boxes with the edge H. NY = 1 makes a line of boxes.
type Grid struct {
	NX, NY int
	H      float64
}

// Index is the place of the box (x, y) in the list of concentrations.
func (g Grid) Index(x, y int) int { return y*g.NX + x }

// MaxStep is the longest stable time step for the diffusion coefficient d:
// H*H/(2d) on a line and H*H/(4d) in a plane. With a longer step a box can give
// away more than it has, and the errors grow from step to step.
func (g Grid) MaxStep(d float64) float64 {
	if g.NY == 1 {
		return g.H * g.H / (2 * d)
	}
	return g.H * g.H / (4 * d)
}

// Step returns the concentrations after the time dt. React gives the rate of
// change by the reaction in the box i, from the old concentrations; nil means no
// reaction. A fast reaction needs a shorter step than MaxStep. For two
// substances, call Step once for each one, both with the old concentrations.
func (g Grid) Step(u []float64, d, dt float64, react func(i int) float64) []float64 {
	if limit := g.MaxStep(d); dt > limit*(1+1e-9) {
		panic(fmt.Sprintf("grid: the step %g is longer than the stable step %g", dt, limit))
	}
	next := append([]float64(nil), u...)
	share := d * dt / (g.H * g.H)
	swap := func(i, j int) {
		flow := share * (u[i] - u[j]) // from i to j; negative if j has more
		next[i] -= flow
		next[j] += flow
	}
	for y := range g.NY {
		for x := range g.NX {
			i := g.Index(x, y)
			if x+1 < g.NX {
				swap(i, i+1)
			}
			if y+1 < g.NY {
				swap(i, i+g.NX)
			}
			if react != nil {
				next[i] += dt * react(i)
			}
		}
	}
	return next
}
