// A program with a fault: it shuffles the sample where it should draw
// with replacement.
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

// reshuffle gives the same values in another order.
func reshuffle(dice *rand.Rand, xs []float64) []float64 {
	again := make([]float64, len(xs))
	copy(again, xs)
	dice.Shuffle(len(again), func(i, j int) {
		again[i], again[j] = again[j], again[i]
	})
	return again
}

func main() {
	sample := []float64{4700, 5250, 5800, 5300, 5300,
		4200, 5550, 4650, 4600, 4400}
	const seed = 11
	dice := rand.New(rand.NewPCG(seed, 1))
	for range 3 {
		again := reshuffle(dice, sample)
		m, err := mean(again)
		if err != nil {
			log.Fatal(err)
		}
		fmt.Printf("%v mean %.0f\n", again, m)
	}
	fmt.Println("seed", seed)
}
