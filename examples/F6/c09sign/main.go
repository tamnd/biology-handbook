// Four signs of a score line, the score and the chance of each.
package main

import (
	"fmt"
	"math"
)

// region chance
// chance gives the chance that a letter with this score is wrong.
func chance(score int) float64 {
	return math.Pow(10, -float64(score)/10)
}

func main() {
	for _, sign := range "+5?I" {
		score := int(sign) - 33
		fmt.Printf("%c  %d - 33 = %d   chance %.4f\n",
			sign, sign, score, chance(score))
	}
}

// endregion
