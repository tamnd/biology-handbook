// A walk that starts at the wrong letter.
package main

import "fmt"

func main() {
	// region loop
	dna := "GCATTA"
	gc := 0
	for i := 1; i < len(dna); i++ {
		// endregion
		if dna[i] == 'G' || dna[i] == 'C' {
			gc++
		}
	}
	fmt.Println(gc, "of", len(dna), "letters are G or C")
}
