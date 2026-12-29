package main

import (
	"fmt"
	"log"
	"os"
	"strconv"
)

func main() {
	if len(os.Args) != 3 {
		log.Fatal("give a FASTA file and the number of a letter")
	}
	_, dna, err := readFasta(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	first, err := strconv.Atoi(os.Args[2])
	if err != nil {
		log.Fatal(err)
	}
	if first < 1 || first+61 > len(dna) {
		log.Fatal("that letter is not in the file, or too near its end")
	}
	table := codonTable()
	// region frames
	for shift := range 3 {
		start := first - 1 + shift
		piece := dna[start : start+60]
		fmt.Printf("from letter %d: %s\n",
			start+1, translate(piece, table))
	}
	// endregion
}
