// The bootstrap interval of the median of ten body masses, in g.
package main

import (
	"errors"
	"fmt"
	"log"
	"math/rand/v2"
	"slices"
)

// median gives the middle value, or the mean of the two in the
// middle. It works on a copy, so the caller keeps the old order.
func median(xs []float64) (float64, error) {
	if len(xs) == 0 {
		return 0, errors.New("median of no values")
	}
	sorted := slices.Clone(xs)
	slices.Sort(sorted)
	middle := len(sorted) / 2
	if len(sorted)%2 == 1 {
		return sorted[middle], nil
	}
	return (sorted[middle-1] + sorted[middle]) / 2, nil
}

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
	const seed, rounds = 11, 10000
	dice := rand.New(rand.NewPCG(seed, 1))
	var medians []float64
	for range rounds {
		m, err := median(resample(dice, sample))
		if err != nil {
			log.Fatal(err)
		}
		medians = append(medians, m)
	}
	slices.Sort(medians)
	own, err := median(sample)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("median %.1f g, from %.1f to %.1f g, seed %d\n",
		own, medians[250], medians[rounds-251], seed)
}
