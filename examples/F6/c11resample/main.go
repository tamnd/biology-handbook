// Three resamples of ten body masses of Gentoo penguins, in g.
package main

import (
	"errors"
	"fmt"
	"log"
	"math/rand/v2"
)

// mean comes from Chapter 5, Many things.
func mean(xs []float64) (float64, error) {
	if len(xs) == 0 {
		return 0, errors.New("mean of no values")
	}
	sum := 0.0
	for _, x := range xs {
		sum += x
	}
	return sum / float64(len(xs)), nil
}

// region resample

// resample draws as many values as xs has. Each draw takes one of
// all the values, so a value can come twice or not at all.
func resample(dice *rand.Rand, xs []float64) []float64 {
	again := make([]float64, len(xs))
	for i := range again {
		again[i] = xs[dice.IntN(len(xs))]
	}
	return again
}

// endregion

func main() {
	sample := []float64{4700, 5250, 5800, 5300, 5300,
		4200, 5550, 4650, 4600, 4400}
	// region three
	const seed = 11
	dice := rand.New(rand.NewPCG(seed, 1))
	for range 3 {
		again := resample(dice, sample)
		m, err := mean(again)
		if err != nil {
			log.Fatal(err)
		}
		fmt.Printf("%v mean %.0f\n", again, m)
	}
	// endregion
	fmt.Println("seed", seed)
}
