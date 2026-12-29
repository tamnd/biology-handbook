package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
)

// region end
// lastLetter gives the last letter of the stop of a frame, counted
// from 1 on the strand of the file, with + or - for the strand.
func lastLetter(f openFrame, sign string, length int) string {
	end := f.start + 3*f.codons + 3
	if sign == "-" {
		end = length - end + 1
	}
	return fmt.Sprint(sign, end)
}

// endregion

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

	geneEnds := make(map[string]int)
	for _, row := range rows[1:] {
		if row[0] == "+" {
			geneEnds["+"+row[2]]++
		} else {
			geneEnds["-"+row[1]]++
		}
	}
	long, atGene, genes, wrong := 0, 0, 0, openFrame{}
	for sign, strand := range map[string]string{"+": dna, "-": other} {
		for shift := range 3 {
			for _, f := range openFrames(strand, shift, 100) {
				long++
				n := geneEnds[lastLetter(f, sign, len(dna))]
				if n > 0 {
					atGene++
					genes += n
				} else if f.codons > wrong.codons {
					wrong = f
				}
			}
		}
	}
	fmt.Println("long open frames:", long)
	fmt.Println("end at the stop of a gene:", atGene)
	fmt.Println("end elsewhere:", long-atGene)
	fmt.Println("longest of these:", wrong.codons, "codons")
	fmt.Println("genes in the record:", len(rows)-1)
	fmt.Println("genes with no long open frame:", len(rows)-1-genes)
}
