package main

import (
	"fmt"
	"log"
	"os"
	"slices"
)

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give the name of one FASTA file")
	}
	_, dna, err := readFasta(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region usage
	gene := dna[15504:18903] // gene J, letters 15505 to 18903
	table := codonTable()
	uses := make(map[string]int)
	for i := 0; i+3 <= len(gene); i += 3 {
		uses[gene[i:i+3]]++
	}
	var codons []string
	for codon, meaning := range table {
		if meaning == 'L' { // leucine
			codons = append(codons, codon)
		}
	}
	slices.Sort(codons)
	for _, codon := range codons {
		fmt.Println(codon, uses[codon])
	}
	// endregion
}
