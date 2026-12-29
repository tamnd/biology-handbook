// The generation changed in place: which copies win?
package main

import (
	"fmt"
	"math/rand/v2"
)

const (
	m      = 12
	worlds = 20000
	seed   = 1
)

// winner runs one world until one ancestor is left and gives its
// place at the start.
func winner(inPlace bool, rng *rand.Rand) int {
	now := make([]int, m)
	for i := range now {
		now[i] = i
	}
	for {
		one := true
		for _, name := range now {
			one = one && name == now[0]
		}
		if one {
			return now[0]
		}
		next := now
		if !inPlace {
			next = make([]int, m)
		}
		for i := range next {
			next[i] = now[rng.IntN(m)]
		}
		now = next
	}
}

func wins(inPlace bool, seed uint64) []int {
	rng := rand.New(rand.NewPCG(seed, 1))
	counts := make([]int, m)
	for range worlds {
		counts[winner(inPlace, rng)]++
	}
	return counts
}

func main() {
	right, wrong := wins(false, seed), wins(true, seed)
	fmt.Printf("%d worlds, times that each ancestor is left\n", worlds)
	fmt.Println("place  new slice  same slice")
	for i := range right {
		fmt.Printf("%5d  %9d  %10d\n", i, right[i], wrong[i])
	}
}
