// How long until all copies come from one copy of the start?
package main

import (
	"fmt"
	"math/rand/v2"
)

const (
	seed   = 1
	worlds = 10000
)

// region time

// generations counts the generations until all m copies have the
// same number, that is, come from one copy of the start.
func generations(m int, rng *rand.Rand) int {
	now := make([]int, m)
	for i := range now {
		now[i] = i
	}
	for g := 0; ; g++ {
		one := true
		for _, name := range now {
			one = one && name == now[0]
		}
		if one {
			return g
		}
		next := make([]int, m)
		for i := range next {
			next[i] = now[rng.IntN(m)]
		}
		now = next
	}
}

// endregion

func main() {
	rng := rand.New(rand.NewPCG(seed, 1))
	fmt.Println("copies  mean generations  shortest  longest")
	for _, m := range []int{6, 12, 24, 48} {
		sum, least, most := 0, 1<<30, 0
		for range worlds {
			g := generations(m, rng)
			sum, least, most = sum+g, min(least, g), max(most, g)
		}
		fmt.Printf("%6d  %16.1f  %8d  %7d\n", m, float64(sum)/worlds, least, most)
	}
}
