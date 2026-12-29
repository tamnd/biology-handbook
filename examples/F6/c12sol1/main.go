// A skin of squares: a scale changes colour more often when many
// of its neighbours have its own colour. The chances are made up.
package main

import (
	"fmt"
	"math/rand/v2"
)

const (
	size = 40
	seed = 1
)

// sameShare gives the share of the neighbours of one scale that
// have its colour.
func sameShare(skin [][]bool, row, col int) float64 {
	same, all := 0, 0
	for r := max(row-1, 0); r <= min(row+1, size-1); r++ {
		for c := max(col-1, 0); c <= min(col+1, size-1); c++ {
			if r == row && c == col {
				continue
			}
			all++
			if skin[r][c] == skin[row][col] {
				same++
			}
		}
	}
	return float64(same) / float64(all)
}

// region change

// next gives the skin one step later, in a new grid.
func next(skin [][]bool, rng *rand.Rand) [][]bool {
	after := make([][]bool, size)
	for row := range after {
		after[row] = make([]bool, size)
		for col := range after[row] {
			chance := 0.01
			if sameShare(skin, row, col) > 0.5 {
				chance = 0.2
			}
			change := rng.Float64() < chance
			after[row][col] = skin[row][col] != change
		}
	}
	return after
}

// endregion

func meanSame(skin [][]bool) float64 {
	sum := 0.0
	for row := range skin {
		for col := range skin[row] {
			sum += sameShare(skin, row, col)
		}
	}
	return sum / (size * size)
}

func main() {
	rng := rand.New(rand.NewPCG(seed, 1))
	skin := make([][]bool, size)
	for row := range skin {
		skin[row] = make([]bool, size)
		for col := range skin[row] {
			skin[row][col] = rng.IntN(2) == 0
		}
	}
	fmt.Println("step  mean share of neighbours with the same colour")
	for step := range 101 {
		if step == 0 || step == 1 || step == 10 || step == 100 {
			fmt.Printf("%4d  %.2f\n", step, meanSame(skin))
		}
		skin = next(skin, rng)
	}
}
