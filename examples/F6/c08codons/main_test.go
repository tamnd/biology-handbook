package main

import (
	"strings"
	"testing"
)

func TestTable(t *testing.T) {
	table := codonTable()
	kinds := make(map[byte]int)
	for _, meaning := range table {
		kinds[meaning]++
	}
	if len(table) != 64 || len(kinds) != 21 || kinds['*'] != 3 {
		t.Errorf("%d codons, %d meanings, %d stops", len(table), len(kinds), kinds['*'])
	}
	for codon, want := range map[string]byte{"ATG": 'M', "TGG": 'W', "TGA": '*', "AAA": 'K', "GGG": 'G', "TTT": 'F', "CTG": 'L'} {
		if table[codon] != want {
			t.Errorf("%s means %c, want %c", codon, table[codon], want)
		}
	}
}

func TestTranslate(t *testing.T) {
	table := codonTable()
	cases := map[string]string{"": "", "AT": "", "ATGGCTTGGTAA": "MAW*", "ATGGCTTGGTA": "MAW", "ATGNNN": "MX"}
	for dna, want := range cases {
		if got := translate(dna, table); got != want {
			t.Errorf("%q gave %q, want %q", dna, got, want)
		}
	}
}

// The protein J of phage lambda, UniProt P03749: 1132 amino acids.
func TestGeneJ(t *testing.T) {
	_, dna, err := readFasta("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	protein := translate(dna[15504:18903], codonTable())
	if len(protein) != 1133 || !strings.HasPrefix(protein, "MGKGSSKGHTPREAKDNLKS") || !strings.HasSuffix(protein, "VMVIKKQALGISVV*") {
		t.Errorf("%d letters: %s", len(protein), protein)
	}
}
