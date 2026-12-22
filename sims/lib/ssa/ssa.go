// Package ssa simulates chemical reactions one event at a time, with the exact
// method of Gillespie (1977, DOI 10.1021/j100540a008). In a cell some molecules
// come in tens, not in billions, and then chance decides how many there are.
//
// The model: the molecules are well mixed in one volume, and the chance that a
// reaction happens in the next short time depends only on the numbers of
// molecules now. It leaves out the places of the molecules and any memory. The
// caller makes the source of random numbers, with a fixed seed.
package ssa

import "math/rand/v2"

// Reaction is one kind of event. Rate gives how often it happens, for each unit
// of time, when the numbers of molecules are n. It must be zero if there are
// too few molecules. Change says what one event adds to each number.
type Reaction struct {
	Rate   func(n []int) float64
	Change []int
}

// Run starts with the numbers n at the time 0 and stops at the time end. It
// calls see at the start and after each event, if see is not nil. It returns
// the numbers at the end and leaves n as it was.
//
// Each turn asks two questions. When is the next event? The waiting time is
// exponential, with the mean 1/total. Which reaction is it? Each one has a
// chance in proportion to its rate.
func Run(rng *rand.Rand, n []int, reactions []Reaction, end float64, see func(t float64, n []int)) []int {
	n = append([]int(nil), n...)
	rates := make([]float64, len(reactions))
	for t := 0.0; ; {
		if see != nil {
			see(t, n)
		}
		total := 0.0
		for i, r := range reactions {
			rates[i] = r.Rate(n)
			total += rates[i]
		}
		if total == 0 {
			return n // nothing can happen any more
		}
		t += rng.ExpFloat64() / total
		if t > end {
			return n
		}
		for i, c := range reactions[pick(rng, rates, total)].Change {
			n[i] += c
		}
	}
}

// pick returns i with the chance rates[i]/total. It throws a point on a line of
// the length total and finds the piece that the point falls on.
func pick(rng *rand.Rand, rates []float64, total float64) int {
	x := rng.Float64() * total
	last := 0
	for i, r := range rates {
		if r == 0 {
			continue
		}
		if x < r {
			return i
		}
		x -= r
		last = i
	}
	return last // round-off can leave x a little above the last piece
}
