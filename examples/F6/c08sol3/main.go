package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
)

// ends gives the stops of the long open frames of one strand in one
// frame. A frame opens at ATG, and with gtg also at GTG.
func ends(strand string, shift, least int, gtg bool) []int {
	var found []int
	start := -1
	for i := shift; i+3 <= len(strand); i += 3 {
		switch codon := strand[i : i+3]; codon {
		case "ATG", "GTG":
			if start < 0 && (codon == "ATG" || gtg) {
				start = i
			}
		case "TAA", "TAG", "TGA":
			if start >= 0 && (i-start)/3 >= least {
				found = append(found, i+3)
			}
			start = -1
		}
	}
	return found
}

func main() {
	_, dna, err := readFasta("lambda.fasta")
	if err != nil {
		log.Fatal(err)
	}
	other, err := reverseComplement(dna)
	if err != nil {
		log.Fatal(err)
	}
	f, err := os.Open("genes.csv")
	if err != nil {
		log.Fatal(err)
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		log.Fatal(err)
	}
	for _, gtg := range []bool{false, true} {
		for _, least := range []int{50, 100} {
			ending := make(map[string]bool)
			for shift := range 3 {
				for _, end := range ends(dna, shift, least, gtg) {
					ending[fmt.Sprint("+", end)] = true
				}
				for _, end := range ends(other, shift, least, gtg) {
					ending[fmt.Sprint("-", len(dna)-end+1)] = true
				}
			}
			genes := 0
			for _, row := range rows[1:] {
				if ending["+"+row[2]] && row[0] == "+" || ending["-"+row[1]] && row[0] == "-" {
					genes++
				}
			}
			fmt.Printf("GTG too: %-5v  least %3d  frames %3d  genes %d of %d\n", gtg, least, len(ending), genes, len(rows)-1)
		}
	}
}
