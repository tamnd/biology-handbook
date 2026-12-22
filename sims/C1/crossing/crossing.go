package main

import (
	"math"
	"math/rand/v2"
	"slices"

	"github.com/tamnd/biology-handbook/sims/lib/walk"
)

// Molecule is a molecule with its diffusion coefficient in µm²/s, measured in
// one medium.
type Molecule struct {
	Name, Medium string
	D            float64
}

// Cell is a cell and its size from side to side in µm.
type Cell struct {
	Name string
	Size float64
}

// The sources of these numbers are in README.md.
var molecules = []Molecule{
	{"oxygen", "water, room temperature", 2000},
	{"glucose", "water, 25 C", 673},
	{"GFP", "salt water", 87},
	{"GFP", "cytoplasm of CHO cells", 27},
	{"GFP", "cytoplasm of E. coli", 7.7},
}

var cells = []Cell{
	{"E. coli, width", 1},
	{"E. coli, length", 2},
	{"budding yeast, haploid", 4},
	{"human red cell, diameter", 7.8},
	{"HeLa cell in a layer", 20},
	{"human egg", 120},
	{"oocyte of Xenopus laevis", 1300},
}

// Scale is the result of the simulation with no units: the mean number of steps
// to go a distance of R steps, over R*R. The law says 1.
type Scale struct {
	Dim, R   int
	Steps    float64 // the mean number of steps
	StepsSE  float64 // its standard error
	Square   float64 // the mean square of the distance at the end
	Median   float64 // half of the walkers need fewer steps
	Slowest5 float64 // 5 per cent of the walkers need more steps than this
}

// Ratio is the crossing time of the simulation over that of the law. The walkers
// step a little over the distance R in 2 and 3 dimensions, so the ratio uses the
// distance that they reached, and not R.
func (s Scale) Ratio() float64 { return s.Steps / s.Square }

// RatioSE is the standard error of Ratio.
func (s Scale) RatioSE() float64 { return s.StepsSE / s.Square }

// measure lets walkers go from the start until they are r steps away.
//
// In 1 dimension the walk can go r steps to the right or r steps to the left.
// Fold the line at the start, and it is a walk that begins at a wall which turns
// it back and ends at the other wall. In 3 dimensions it goes from the centre of
// a ball to its surface.
func measure(rng *rand.Rand, dim, r, walkers int) Scale {
	steps := make([]float64, walkers)
	s := Scale{Dim: dim, R: r}
	for i := range steps {
		n, square := walk.Escape(rng, dim, r)
		steps[i] = float64(n)
		s.Square += float64(square) / float64(walkers)
	}
	s.Steps, s.StepsSE = walk.Mean(steps)
	s.Median, s.Slowest5 = quantile(steps, 0.5), quantile(steps, 0.95)
	return s
}

// Row is one cell with one molecule.
type Row struct {
	Cell
	Molecule
	// Wall is the time L*L/(2D) from one flat wall to the wall opposite, at the
	// distance L. The first wall turns the molecules back.
	Wall, WallSim, WallSE float64
	// Centre is the time (L/2)*(L/2)/(6D) from the centre of a ball of this size
	// to its surface.
	Centre, CentreSim, CentreSE float64
}

// table turns the two results with no units into seconds, for each cell and each
// molecule. Line must come from 1 dimension and ball from 3.
func table(line, ball Scale) []Row {
	var rows []Row
	for _, c := range cells {
		for _, m := range molecules {
			wall := walk.CrossTime(1, c.Size, m.D)
			centre := walk.CrossTime(3, c.Size/2, m.D)
			rows = append(rows, Row{
				Cell: c, Molecule: m,
				Wall: wall, WallSim: wall * line.Ratio(), WallSE: wall * line.RatioSE(),
				Centre: centre, CentreSim: centre * ball.Ratio(), CentreSE: centre * ball.RatioSE(),
			})
		}
	}
	return rows
}

// slope is the slope of the best straight line through log(Steps) against
// log(distance). The law says 2: the time grows as the square of the length.
func slope(scales []Scale) float64 {
	var n, sx, sy, sxx, sxy float64
	for _, s := range scales {
		x, y := math.Log(s.Square)/2, math.Log(s.Steps)
		n, sx, sy, sxx, sxy = n+1, sx+x, sy+y, sxx+x*x, sxy+x*y
	}
	return (n*sxy - sx*sy) / (n*sxx - sx*sx)
}

// quantile returns the number that the share q of the numbers x is below.
func quantile(x []float64, q float64) float64 {
	sorted := slices.Sorted(slices.Values(x))
	return sorted[int(q*float64(len(sorted)-1))]
}
