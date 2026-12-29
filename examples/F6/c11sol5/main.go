// How often does a small test miss a fault? The chance of a wrinkled
// pea is 1/3 here, where 1/4 is right.
package main

import (
	"fmt"
	"math"
	"math/rand/v2"
)

// passes counts the runs in which the faulty function gets through
// a test that allows 4 standard deviations.
func passes(dice *rand.Rand, chance float64, peas, runs int) int {
	want := 0.25 * float64(peas)
	room := 4 * math.Sqrt(float64(peas)*0.25*0.75)
	count := 0
	for range runs {
		wrinkled := 0
		for range peas {
			if dice.Float64() < chance {
				wrinkled++
			}
		}
		if math.Abs(float64(wrinkled)-want) <= room {
			count++
		}
	}
	return count
}

func main() {
	const seed, runs = 11, 1000
	fmt.Println("peas   faulty function passes, seed", seed)
	for _, peas := range []int{80, 800, 8000} {
		dice := rand.New(rand.NewPCG(seed, 1))
		count := passes(dice, 1.0/3, peas, runs)
		fmt.Printf("%4d   %4d of %d\n", peas, count, runs)
	}
}
