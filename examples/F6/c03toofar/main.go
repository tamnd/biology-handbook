// One step too many along six letters of DNA.
package main

import "fmt"

func main() {
	dna := "ATGCGA"
	gc := 0
	// region line
	for i := 0; i <= len(dna); i++ {
		// endregion
		if dna[i] == 'G' || dna[i] == 'C' {
			gc++
		}
	}
	fmt.Println(gc, "of", len(dna), "letters are G or C")
}
