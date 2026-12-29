// Twelve copies of a gene in a small population, one letter for each.
package main

import (
	"fmt"
	"math/rand/v2"
	"slices"
	"strings"
)

const seed = 1

// region next

// nextGeneration draws each new copy from the copies of now.
func nextGeneration(now []string, rng *rand.Rand) []string {
	next := make([]string, len(now))
	for i := range next {
		next[i] = now[rng.IntN(len(now))]
	}
	slices.Sort(next)
	return next
}

// endregion

// run gives the generations until all copies have one letter.
func run(m int, seed uint64) [][]string {
	rng := rand.New(rand.NewPCG(seed, 1))
	now := strings.Split("abcdefghijklmnopqrstuvwxyz"[:m], "")
	all := [][]string{now}
	for now[0] != now[len(now)-1] {
		now = nextGeneration(now, rng)
		all = append(all, now)
	}
	return all
}

func main() {
	fmt.Println("seed", seed)
	for generation, copies := range run(12, seed) {
		fmt.Printf("%2d  %s\n", generation, strings.Join(copies, " "))
	}
}
