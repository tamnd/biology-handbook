// How sure is a share of sprouted seeds? 1 is a seed that sprouted,
// 0 a seed that did not.
package main

import (
	"errors"
	"fmt"
	"log"
	"math/rand/v2"
	"slices"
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

// resample draws as many values as xs has. Each draw takes one of
// all the values, so a value can come twice or not at all.
func resample(dice *rand.Rand, xs []float64) []float64 {
	again := make([]float64, len(xs))
	for i := range again {
		again[i] = xs[dice.IntN(len(xs))]
	}
	return again
}

// tray gives a tray of seeds, of which the first ones sprouted.
func tray(sprouted, seeds int) []float64 {
	xs := make([]float64, seeds)
	for i := range sprouted {
		xs[i] = 1
	}
	return xs
}

func main() {
	const seed, rounds = 11, 10000
	for _, sprouted := range []int{17, 20} {
		dice := rand.New(rand.NewPCG(seed, 1))
		var shares []float64
		for range rounds {
			share, err := mean(resample(dice, tray(sprouted, 20)))
			if err != nil {
				log.Fatal(err)
			}
			shares = append(shares, share)
		}
		slices.Sort(shares)
		fmt.Printf("%d of 20: from %.2f to %.2f, seed %d\n", sprouted,
			shares[250], shares[rounds-251], seed)
	}
}
