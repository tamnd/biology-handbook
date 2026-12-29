// 120 throws of the die of the machine, five times over. The seeds
// 1 to 5 give the five rows.
package main

import (
	"fmt"
	"math/rand/v2"
)

// region count

// countFaces throws a die and counts how often each face comes up.
// counts[1] belongs to the face 1, and counts[0] must stay 0.
func countFaces(dice *rand.Rand, throws int) []int {
	counts := make([]int, 7)
	for range throws {
		face := dice.IntN(6) + 1
		counts[face]++
	}
	return counts
}

// endregion

func main() {
	fmt.Println("seed    1    2    3    4    5    6")
	for seed := uint64(1); seed <= 5; seed++ {
		dice := rand.New(rand.NewPCG(seed, 1))
		counts := countFaces(dice, 120)
		fmt.Printf("%4d", seed)
		for face := 1; face <= 6; face++ {
			fmt.Printf("%5d", counts[face])
		}
		fmt.Println()
	}
}
