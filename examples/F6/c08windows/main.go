package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give the name of one FASTA file")
	}
	_, dna, err := readFasta(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("first   last  G+C, percent")
	// region windows
	const size = 5000
	for start := 0; start < len(dna); start += size {
		end := min(start+size, len(dna))
		share, err := gcFraction(dna[start:end])
		if err != nil {
			log.Fatal(err)
		}
		bar := strings.Repeat("#", int(50*share))
		fmt.Printf("%5d  %5d  %.1f %s\n",
			start+1, end, 100*share, bar)
	}
	// endregion
}
