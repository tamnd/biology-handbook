// Ten Gentoo penguins, taken by chance from the table.
package main

import (
	"fmt"
	"log"
	"math/rand/v2"
	"os"
)

// massesOf gives the body masses in g of one species.
func massesOf(birds []penguin, species string) []float64 {
	var masses []float64
	for _, bird := range birds {
		if bird.species == species {
			masses = append(masses, bird.mass)
		}
	}
	return masses
}

// region take

// take gives k of the values, drawn by chance, none of them twice.
func take(dice *rand.Rand, xs []float64, k int) []float64 {
	mixed := make([]float64, len(xs))
	copy(mixed, xs)
	dice.Shuffle(len(mixed), func(i, j int) {
		mixed[i], mixed[j] = mixed[j], mixed[i]
	})
	return mixed[:k]
}

// endregion

func main() {
	log.SetFlags(0)
	if len(os.Args) != 2 {
		log.Fatal("use: go run . FILE.csv")
	}
	birds, _, err := readPenguins(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region ten
	const seed = 11
	dice := rand.New(rand.NewPCG(seed, 1))
	gentoo := massesOf(birds, "Gentoo")
	fmt.Println(len(gentoo), "Gentoo penguins, seed", seed)
	fmt.Println(take(dice, gentoo, 10))
	// endregion
}
