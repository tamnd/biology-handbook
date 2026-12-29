// Bean shoots with and without plant food (made-up heights in mm).
// How sure is the difference of the two means?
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

// difference gives the mean of xs less the mean of ys.
func difference(xs, ys []float64) (float64, error) {
	x, err := mean(xs)
	if err != nil {
		return 0, err
	}
	y, err := mean(ys)
	if err != nil {
		return 0, err
	}
	return x - y, nil
}

func main() {
	fed := []float64{148, 162, 155, 171, 139, 166, 158, 150}
	plain := []float64{141, 150, 137, 159, 146, 152, 133, 144}
	const seed, rounds = 11, 10000
	dice := rand.New(rand.NewPCG(seed, 1))
	var results []float64
	for range rounds {
		// Each group is drawn from its own shoots.
		d, err := difference(resample(dice, fed),
			resample(dice, plain))
		if err != nil {
			log.Fatal(err)
		}
		results = append(results, d)
	}
	slices.Sort(results)
	own, err := difference(fed, plain)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("difference %.1f mm, from %.1f to %.1f mm, seed %d\n",
		own, results[250], results[rounds-251], seed)
}
