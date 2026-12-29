package main

import (
	"fmt"
	"log"
	"os"
)

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give the name of one FASTA file")
	}
	_, dna, err := readFasta(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region cuts
	const site = "GAATTC"
	last := 0 // letters before the last cut
	for i := 0; i+len(site) <= len(dna); i++ {
		if dna[i:i+len(site)] == site {
			cut := i + 1 // the enzyme cuts after the letter G
			fmt.Printf("cut after letter %5d, piece %5d\n",
				cut, cut-last)
			last = cut
		}
	}
	fmt.Println("the last piece:", len(dna)-last)
	// endregion
}
