// Where does the small word ATG begin?
package main

import "fmt"

func main() {
	// region loop
	dna := "GGGCGGCGACCTCGCGGGTTTTCGCTATTTATGAAAATTTTCCGGTTT"
	for i := 0; i < len(dna)-2; i++ {
		if dna[i] == 'A' && dna[i+1] == 'T' && dna[i+2] == 'G' {
			fmt.Println("ATG begins at letter", i+1)
		}
	}
	// endregion
}
