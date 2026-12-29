// How often does the bootstrap interval hold the mean of all the
// birds? The table is the island here, so the answer is known.
package main

import (
	"errors"
	"fmt"
	"log"
	"math/rand/v2"
	"os"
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

// region hits

// hits draws many samples of n birds from the island, and counts
// the intervals that hold the true mean.
func hits(dice *rand.Rand, island []float64, truth float64,
	n, samples int) (int, error) {
	const rounds = 1000
	count := 0
	for range samples {
		sample := make([]float64, n)
		for i := range sample {
			sample[i] = island[dice.IntN(len(island))]
		}
		means, err := bootstrapMeans(dice, sample, rounds)
		if err != nil {
			return 0, err
		}
		if means[25] <= truth && truth <= means[rounds-26] {
			count++
		}
	}
	return count, nil
}

// endregion

func main() {
	log.SetFlags(0)
	if len(os.Args) != 2 {
		log.Fatal("use: go run . FILE.csv")
	}
	birds, _, err := readPenguins(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	var island []float64
	for _, bird := range birds {
		if bird.species == "Gentoo" {
			island = append(island, bird.mass)
		}
	}
	truth, err := mean(island)
	if err != nil {
		log.Fatal(err)
	}
	const seed, samples = 11, 2000
	fmt.Println("birds  intervals with the true mean, seed", seed)
	for _, n := range []int{3, 5, 10, 20, 50} {
		dice := rand.New(rand.NewPCG(seed, 1))
		count, err := hits(dice, island, truth, n, samples)
		if err != nil {
			log.Fatal(err)
		}
		share := 100 * float64(count) / samples
		fmt.Printf("%5d  %4d of %d, %.0f %%\n", n, count, samples, share)
	}
}
