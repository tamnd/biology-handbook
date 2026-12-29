// How sure is the mean of ten body masses? The bootstrap interval.
package main

import (
	"errors"
	"fmt"
	"log"
	"math"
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

// region means

// bootstrapMeans gives the means of many resamples, in order.
func bootstrapMeans(dice *rand.Rand, xs []float64,
	rounds int) ([]float64, error) {
	var means []float64
	for range rounds {
		m, err := mean(resample(dice, xs))
		if err != nil {
			return nil, err
		}
		means = append(means, m)
	}
	slices.Sort(means)
	return means, nil
}

// endregion

func main() {
	sample := []float64{4700, 5250, 5800, 5300, 5300,
		4200, 5550, 4650, 4600, 4400}
	// region interval
	const seed, rounds = 11, 10000
	dice := rand.New(rand.NewPCG(seed, 1))
	means, err := bootstrapMeans(dice, sample, rounds)
	if err != nil {
		log.Fatal(err)
	}
	// Leave out the 250 smallest and the 250 largest means.
	low, high := means[250], means[rounds-251]
	fmt.Printf("from %.1f to %.1f g, seed %d\n", low, high, seed)
	// endregion
	fmt.Printf("standard deviation of the means: %.1f g\n",
		deviation(means))
}

// deviation gives the standard deviation, with the divisor n.
func deviation(xs []float64) float64 {
	centre, squares := 0.0, 0.0
	for _, x := range xs {
		centre += x / float64(len(xs))
	}
	for _, x := range xs {
		squares += (x - centre) * (x - centre) / float64(len(xs))
	}
	return math.Sqrt(squares)
}
