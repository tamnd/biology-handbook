// A program of a colleague, to read.
package main

import "fmt"

func main() {
	dna := "GGGCGGCGACCTCGCGGGTTTTCGCTATTTATGAAAATTTTCCGGTTT"
	// region loop
	here, best := 1, 1
	for i := 1; i < len(dna); i++ {
		if dna[i] == dna[i-1] {
			here++
		} else {
			here = 1
		}
		if here > best {
			best = here
		}
	}
	// endregion
	fmt.Println(best)
}
