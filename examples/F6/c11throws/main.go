// Ten throws of a die that the machine only imitates.
package main

import (
	"fmt"
	"math/rand/v2"
)

func main() {
	// region throws
	const seed = 11
	dice := rand.New(rand.NewPCG(seed, 1))
	for range 10 {
		fmt.Print(dice.IntN(6)+1, " ")
	}
	fmt.Println(" seed", seed)
	// endregion
}
