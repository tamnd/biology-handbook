// The bootstrap of the largest value. It looks fine and is wrong.
package main

import (
	"fmt"
	"math/rand/v2"
	"slices"
)

// resample draws as many values as xs has. Each draw takes one of
// all the values, so a value can come twice or not at all.
func resample(dice *rand.Rand, xs []float64) []float64 {
	again := make([]float64, len(xs))
	for i := range again {
		again[i] = xs[dice.IntN(len(xs))]
	}
	return again
}

func main() {
	sample := []float64{4700, 5250, 5800, 5300, 5300,
		4200, 5550, 4650, 4600, 4400}
	// region largest
	const seed, rounds = 11, 10000
	dice := rand.New(rand.NewPCG(seed, 1))
	heaviest := slices.Max(sample)
	same, above := 0, 0
	for range rounds {
		top := slices.Max(resample(dice, sample))
		if top == heaviest {
			same++
		}
		if top > heaviest {
			above++
		}
	}
	fmt.Println("heaviest of the ten:", heaviest, "g")
	fmt.Println("the same in", same, "resamples of", rounds)
	fmt.Println("heavier in", above, "of them, seed", seed)
	// endregion
}
