// Snails that graze on the glass of an aquarium. All numbers are made up.
package main

import (
	"fmt"
	"math/rand/v2"
)

const (
	size   = 20   // the glass has size times size squares
	nSnail = 20   // number of snails
	regrow = 0.05 // chance that a bare square is green an hour later
	seed   = 1
)

// region snail
type snail struct {
	row, col, meals int
}

// walk moves the snail one square up, down, left or right.
// At the edge of the glass it stays inside.
func (s *snail) walk(rng *rand.Rand) {
	switch rng.IntN(4) {
	case 0:
		s.row = max(s.row-1, 0)
	case 1:
		s.row = min(s.row+1, size-1)
	case 2:
		s.col = max(s.col-1, 0)
	case 3:
		s.col = min(s.col+1, size-1)
	}
}

// endregion

// jump puts the snail on any square, each with the same chance.
func (s *snail) jump(rng *rand.Rand) {
	s.row, s.col = rng.IntN(size), rng.IntN(size)
}

// region hour

// oneHour moves each snail, lets it eat, and lets algae grow.
func oneHour(green [][]bool, snails []snail, rng *rand.Rand) {
	for i := range snails {
		s := &snails[i]
		s.walk(rng)
		if green[s.row][s.col] {
			green[s.row][s.col] = false
			s.meals++
		}
	}
	grow(green, rng)
}

// endregion

// oneHourOfJumps is the same hour with jumps in place of steps.
func oneHourOfJumps(green [][]bool, snails []snail, rng *rand.Rand) {
	for i := range snails {
		s := &snails[i]
		s.jump(rng)
		if green[s.row][s.col] {
			green[s.row][s.col] = false
			s.meals++
		}
	}
	grow(green, rng)
}

// region grow
func grow(green [][]bool, rng *rand.Rand) {
	for row := range green {
		for col := range green[row] {
			if !green[row][col] && rng.Float64() < regrow {
				green[row][col] = true
			}
		}
	}
}

// endregion

func newWorld(rng *rand.Rand) ([][]bool, []snail) {
	green := make([][]bool, size)
	for row := range green {
		green[row] = make([]bool, size)
		for col := range green[row] {
			green[row][col] = true
		}
	}
	snails := make([]snail, nSnail)
	for i := range snails {
		snails[i].jump(rng)
	}
	return green, snails
}

func count(green [][]bool) int {
	n := 0
	for _, row := range green {
		for _, g := range row {
			if g {
				n++
			}
		}
	}
	return n
}

// share gives the green share of the glass after each hour.
func share(hours int, walk bool, seed uint64) []float64 {
	rng := rand.New(rand.NewPCG(seed, 1))
	green, snails := newWorld(rng)
	shares := []float64{1}
	for range hours {
		if walk {
			oneHour(green, snails, rng)
		} else {
			oneHourOfJumps(green, snails, rng)
		}
		shares = append(shares, float64(count(green))/(size*size))
	}
	return shares
}

func mean(xs []float64) float64 {
	sum := 0.0
	for _, x := range xs {
		sum += x
	}
	return sum / float64(len(xs))
}

func main() {
	fmt.Printf("seed %d, %d snails, %d squares\n", seed, nSnail, size*size)
	walks, jumps := share(10000, true, seed), share(10000, false, seed)
	fmt.Println("green share of the glass")
	fmt.Println("        hour  walk  jump")
	for _, hour := range []int{0, 1, 10, 100, 1000, 10000} {
		fmt.Printf("%12d  %.2f  %.2f\n", hour, walks[hour], jumps[hour])
	}
	fmt.Printf("mean of last  %.2f  %.2f\n", mean(walks[1001:]), mean(jumps[1001:]))
	fmt.Println("9000 hours")
}
