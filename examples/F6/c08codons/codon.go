package main

import "strings"

// region table
// meanings holds one letter for each of the 64 codons, in the
// order TTT, TTC, TTA, TTG, TCT and so on. The star is a stop.
const meanings = "FFLLSSSSYY**CC*W" +
	"LLLLPPPPHHQQRRRR" +
	"IIIMTTTTNNKKSSRR" +
	"VVVVAAAADDEEGGGG"

// codonTable builds the map from a codon to its meaning.
func codonTable() map[string]byte {
	table := make(map[string]byte)
	letters := []string{"T", "C", "A", "G"}
	for _, first := range letters {
		for _, second := range letters {
			for _, third := range letters {
				codon := first + second + third
				table[codon] = meanings[len(table)]
			}
		}
	}
	return table
}

// endregion

// region translate
// translate reads dna in steps of three from its first letter and
// writes one letter for each codon, X for a codon it cannot read.
func translate(dna string, table map[string]byte) string {
	var protein strings.Builder
	for i := 0; i+3 <= len(dna); i += 3 {
		meaning, ok := table[dna[i:i+3]]
		if !ok {
			meaning = 'X'
		}
		protein.WriteByte(meaning)
	}
	return protein.String()
}

// endregion
