// The share of G and C in 48 letters, with a wrong answer.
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
	fmt.Println(gc/len(dna)*100, "percent of the letters are G or C")
	// endregion
}
