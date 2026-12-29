// A walk along six letters of DNA, one letter in each round.
package main

import "fmt"

func main() {
	// region loop
	dna := "ATGCGA"
	gc := 0
	for i := 0; i < len(dna); i++ {
		if dna[i] == 'G' || dna[i] == 'C' {
			gc++
		}
		fmt.Printf("i = %d   letter %q   gc = %d\n", i, dna[i], gc)
	}
	fmt.Println(gc, "of", len(dna), "letters are G or C")
	// endregion
}
