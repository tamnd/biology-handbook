// Cutaxis gives the heights of two bars for two starts of the
// axis. The means come from Chapter 7.
package main

import "fmt"

const (
	adelieMeanGrams = 3700.7
	gentooMeanGrams = 5076.0
)

// barHeight is the height in mm of a bar when 100 g take 1 mm.
func barHeight(massGrams, startGrams float64) float64 {
	return (massGrams - startGrams) / 100
}

func main() {
	for _, start := range []float64{0, 3600} {
		a := barHeight(adelieMeanGrams, start)
		g := barHeight(gentooMeanGrams, start)
		fmt.Printf("axis from %4.0f g: bars of %4.1f and %4.1f mm, "+
			"%4.1f times\n", start, a, g, g/a)
	}
}
