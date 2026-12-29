// Eight pots with bean seedlings: chance says which four get light.
package main

import (
	"fmt"
	"math/rand/v2"
)

// mixedPots gives the numbers 1 to n in an order set by chance.
func mixedPots(dice *rand.Rand, n int) []int {
	pots := make([]int, n)
	for i := range pots {
		pots[i] = i + 1
	}
	dice.Shuffle(len(pots), func(i, j int) {
		pots[i], pots[j] = pots[j], pots[i]
	})
	return pots
}

func main() {
	const seed = 42
	pots := mixedPots(rand.New(rand.NewPCG(seed, 1)), 8)
	fmt.Println("light:", pots[:4])
	fmt.Println("dark: ", pots[4:])
	fmt.Println("seed", seed)
}
