// The share of a variant that makes no difference, in many small worlds.
package main

import (
	"fmt"
	"math/rand/v2"
)

const (
	m      = 12    // copies of the gene in each world
	start  = 3     // copies of the variant at the start
	worlds = 10000 // number of worlds
	seed   = 1
)

// region copies

// nextCount draws m new copies out of m old ones, of which k are
// the variant, and counts the variants among the new copies.
func nextCount(k, m int, rng *rand.Rand) int {
	count := 0
	for range m {
		if rng.IntN(m) < k {
			count++
		}
	}
	return count
}

// endregion

// summary gives the mean share, the worlds without the variant and
// the worlds with nothing else.
func summary(counts []int, m int) (mean float64, lost, fixed int) {
	sum := 0
	for _, k := range counts {
		sum += k
		if k == 0 {
			lost++
		}
		if k == m {
			fixed++
		}
	}
	return float64(sum) / float64(m*len(counts)), lost, fixed
}

func main() {
	rng := rand.New(rand.NewPCG(seed, 1))
	counts := make([]int, worlds)
	for i := range counts {
		counts[i] = start
	}
	fmt.Printf("seed %d, %d worlds, %d of %d copies\n", seed, worlds, start, m)
	fmt.Println("generation  mean share  lost  fixed")
	for generation := range 101 {
		switch generation {
		case 0, 1, 5, 10, 20, 50, 100:
			mean, lost, fixed := summary(counts, m)
			fmt.Printf("%10d  %10.4f  %4d  %5d\n", generation, mean, lost, fixed)
		}
		for i := range counts {
			counts[i] = nextCount(counts[i], m, rng)
		}
	}
}
