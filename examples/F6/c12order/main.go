// Does the place in the slice change how much a snail eats?
package main

import (
	"fmt"
	"math/rand/v2"
)

const (
	size   = 20   // the glass has size times size squares
	nSnail = 100  // number of snails
	regrow = 0.05 // chance that a bare square is green an hour later
	seed   = 1
)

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

// jump puts the snail on any square, each with the same chance.
func (s *snail) jump(rng *rand.Rand) {
	s.row, s.col = rng.IntN(size), rng.IntN(size)
}

// oneHour moves each snail in the order of the slice.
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

// oneFairHour moves them in a new order each hour.
func oneFairHour(green [][]bool, snails []snail, rng *rand.Rand) {
	// region fair
	for _, i := range rng.Perm(len(snails)) {
		s := &snails[i]
		// endregion
		s.walk(rng)
		if green[s.row][s.col] {
			green[s.row][s.col] = false
			s.meals++
		}
	}
	grow(green, rng)
}

func grow(green [][]bool, rng *rand.Rand) {
	for row := range green {
		for col := range green[row] {
			if !green[row][col] && rng.Float64() < regrow {
				green[row][col] = true
			}
		}
	}
}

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

// mealsByPlace gives the mean number of meals in a day for the
// snails in places 0 to 19, 20 to 39, and so on.
func mealsByPlace(days int, fair bool, seed uint64) []float64 {
	rng := rand.New(rand.NewPCG(seed, 1))
	green, snails := newWorld(rng)
	for range 24 * days {
		if fair {
			oneFairHour(green, snails, rng)
		} else {
			oneHour(green, snails, rng)
		}
	}
	means := make([]float64, 5)
	for i, s := range snails {
		means[i/20] += float64(s.meals) / 20 / float64(days)
	}
	return means
}

func main() {
	fmt.Printf("seed %d, %d snails, 1000 days\n", seed, nSnail)
	fixed, fair := mealsByPlace(1000, false, seed), mealsByPlace(1000, true, seed)
	fmt.Println("meals of one snail in a day")
	fmt.Println("place in slice  fixed order  new order")
	for g := range fixed {
		fmt.Printf("%7d to %2d  %12.2f  %9.2f\n", 20*g, 20*g+19, fixed[g], fair[g])
	}
}
