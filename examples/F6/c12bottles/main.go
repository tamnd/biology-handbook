// Small worlds that start like the 107 bottles of Peter Buri (1956).
package main

import (
	"fmt"
	"math/rand/v2"
)

const seed = 1

// nextCount is the function of the program share.
func nextCount(k, m int, rng *rand.Rand) int {
	count := 0
	for range m {
		if rng.IntN(m) < k {
			count++
		}
	}
	return count
}

// mixed starts 107 worlds with half of m copies and counts the
// worlds that still have both variants after 19 generations.
func mixed(m int, rng *rand.Rand) int {
	n := 0
	for range 107 {
		k := m / 2
		for range 19 {
			k = nextCount(k, m, rng)
		}
		if k > 0 && k < m {
			n++
		}
	}
	return n
}

func main() {
	rng := rand.New(rand.NewPCG(seed, 1))
	fmt.Printf("seed %d, 1000 sets of 107 worlds, 19 generations\n", seed)
	fmt.Println("copies  worlds with both variants: mean, least, most")
	for _, m := range []int{32, 18} {
		sum, least, most := 0, 107, 0
		for range 1000 {
			n := mixed(m, rng)
			sum, least, most = sum+n, min(least, n), max(most, n)
		}
		fmt.Printf("%6d  %31.1f  %5d  %4d\n", m, float64(sum)/1000, least, most)
	}
}
