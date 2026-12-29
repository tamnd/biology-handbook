// A program with a fault: the dice are made anew for each pea.
package main

import (
	"fmt"
	"math/rand/v2"
)

// pod gives a row of peas: o is a round pea, w a wrinkled one.
func pod(seed uint64, peas int) string {
	row := ""
	// region fault
	for range peas {
		dice := rand.New(rand.NewPCG(seed, 1))
		if dice.Float64() < 0.25 {
			// endregion
			row += "w"
		} else {
			row += "o"
		}
	}
	return row
}

func main() {
	for _, seed := range []uint64{1, 2, 3, 4, 5, 6} {
		fmt.Println("seed", seed, "gives", pod(seed, 8))
	}
}
