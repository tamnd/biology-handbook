package main

import (
	"fmt"
	"strings"
)

func main() {
	// region program
	dna := "ATGCA"
	dna = strings.ReplaceAll(dna, "A", "T")
	dna = strings.ReplaceAll(dna, "T", "A")
	dna = strings.ReplaceAll(dna, "C", "G")
	dna = strings.ReplaceAll(dna, "G", "C")
	// endregion
	fmt.Println(dna)
}
