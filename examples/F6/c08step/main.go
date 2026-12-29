package main

import "fmt"

func main() {
	// region program
	dna := "ATGGCTTGGTAA"
	for i := 0; i+3 <= len(dna); i++ {
		fmt.Print(dna[i:i+3], " ")
	}
	// endregion
	fmt.Println()
}
