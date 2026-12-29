// Penguins reads the raw table, says what it left out, and
// prints the mean body mass of each species.
package main

import (
	"fmt"
	"log"
	"os"
)

// region mean-by

// meanBy gives the mean body mass of each species.
func meanBy(birds []penguin) map[string]float64 {
	sum := map[string]float64{}
	n := map[string]int{}
	for _, bird := range birds {
		sum[bird.species] += bird.mass
		n[bird.species]++
	}
	means := map[string]float64{}
	for species := range sum {
		means[species] = sum[species] / float64(n[species])
	}
	return means
}

// endregion

func main() {
	log.SetFlags(0)
	if len(os.Args) != 2 {
		log.Fatal("use: go run . FILE.csv")
	}
	birds, skipped, err := readPenguins(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region notes
	for _, note := range skipped {
		fmt.Fprintln(os.Stderr, note)
	}
	fmt.Println(len(birds), "kept,", len(skipped), "left out")
	// endregion

	means := meanBy(birds)
	for _, species := range []string{"Adelie", "Chinstrap", "Gentoo"} {
		fmt.Printf("%-10s %7.1f g\n", species, means[species])
	}
}
