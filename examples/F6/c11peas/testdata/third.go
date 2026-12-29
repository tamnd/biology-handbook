// Pods of peas made by chance. In Mendel's garden about one pea in
// four of such plants was wrinkled.
package main

import (
	"fmt"
	"math/rand/v2"
)

// region pod

// pod gives a row of peas: o is a round pea, w a wrinkled one.
func pod(dice *rand.Rand, peas int) string {
	row := ""
	for range peas {
		if dice.Float64() < 1.0/3 {
			row += "w"
		} else {
			row += "o"
		}
	}
	return row
}

// endregion

// wrinkled counts the wrinkled peas among many.
func wrinkled(dice *rand.Rand, peas int) int {
	count := 0
	for _, pea := range pod(dice, peas) {
		if pea == 'w' {
			count++
		}
	}
	return count
}

func main() {
	// region seeds
	for _, seed := range []uint64{1, 2, 3, 1} {
		dice := rand.New(rand.NewPCG(seed, 1))
		fmt.Println("seed", seed, "gives", pod(dice, 8))
	}
	// endregion
}
