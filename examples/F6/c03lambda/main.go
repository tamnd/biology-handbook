// G and C in the first 48 letters of phage lambda (J02459.1).
package main

import "fmt"

func main() {
	// region count
	dna := "GGGCGGCGACCTCGCGGGTTTTCGCTATTTATGAAAATTTTCCGGTTT"
	gc := 0
	for _, letter := range dna {
		if letter == 'G' || letter == 'C' {
			gc++
		}
	}
	share := 100 * float64(gc) / float64(len(dna))
	fmt.Printf("%d of %d letters, %.1f percent\n", gc, len(dna), share)
	// endregion
}
