// All 27 resamples of the three values 1, 2 and 6, with no dice.
package main

import "fmt"

// allMeans gives the mean of each resample of three values.
func allMeans(xs [3]float64) []float64 {
	var means []float64
	for _, a := range xs {
		for _, b := range xs {
			for _, c := range xs {
				means = append(means, (a+b+c)/3)
			}
		}
	}
	return means
}

// spread gives the mean and the variance, with the divisor n.
func spread(xs []float64) (centre, variance float64) {
	for _, x := range xs {
		centre += x / float64(len(xs))
	}
	for _, x := range xs {
		variance += (x - centre) * (x - centre) / float64(len(xs))
	}
	return centre, variance
}

func main() {
	means := allMeans([3]float64{1, 2, 6})
	centre, variance := spread(means)
	fmt.Printf("%d resamples, mean %.4f, variance %.4f\n",
		len(means), centre, variance)
}
