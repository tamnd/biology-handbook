// The numbers that the figures of the chapter draw. The book does not print it.
package main

import (
	"fmt"
	"math/rand/v2"
	"slices"
)

const (
	size   = 20   // the glass has size times size squares
	nSnail = 20   // number of snails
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

// parents draws the parent of each new copy, in order.
func parents(m int, rng *rand.Rand) []int {
	p := make([]int, m)
	for i := range p {
		p[i] = rng.IntN(m)
	}
	slices.Sort(p)
	return p
}

func main() {
	// The glass after 24 hours, and the last hours of one snail.
	rng := rand.New(rand.NewPCG(seed, 1))
	green, snails := newWorld(rng)
	track := [][2]int{{snails[0].row, snails[0].col}}
	for range 24 {
		oneHour(green, snails, rng)
		track = append(track, [2]int{snails[0].row, snails[0].col})
	}
	for _, row := range green {
		text := ""
		for _, g := range row {
			if g {
				text += "g"
			} else {
				text += "."
			}
		}
		fmt.Println(text)
	}
	for _, s := range snails {
		fmt.Print(s.row, ",", s.col, " ")
	}
	fmt.Println()
	fmt.Println(track)
	fmt.Println("hour walk jump")
	walks, jumps := share(200, true, seed), share(200, false, seed)
	for hour := 0; hour <= 200; hour += 2 {
		fmt.Printf("%d %.4f %.4f\n", hour, walks[hour], jumps[hour])
	}
	// The family tree of the copies of the program gene.
	for _, s := range []uint64{1, 2, 3, 4, 5, 6, 7, 8, 9, 10} {
		rng = rand.New(rand.NewPCG(s, 1))
		row, generations := []rune("abcdefghijkl"), 0
		fmt.Println("gene seed", s)
		for row[0] != row[11] {
			p := parents(12, rng)
			next := make([]rune, 12)
			for i := range next {
				next[i] = row[p[i]]
			}
			row = next
			generations++
			fmt.Println(string(row), p)
		}
		fmt.Println("generations", generations)
	}
}
