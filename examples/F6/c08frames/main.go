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
	other, err := reverseComplement(dna)
	if err != nil {
		log.Fatal(err)
	}
	// region six
	total := 0
	for k, strand := range []string{dna, other} {
		for shift := range 3 {
			long := openFrames(strand, shift, 100)
			longest := openFrame{}
			for _, f := range long {
				if f.codons > longest.codons {
					longest = f
				}
			}
			total += len(long)
			fmt.Printf("%s strand, frame %d: %2d found, "+
				"longest %4d codons\n",
				[]string{"this ", "other"}[k],
				shift+1, len(long), longest.codons)
		}
	}
	fmt.Println("in all:", total)
	// endregion
}
