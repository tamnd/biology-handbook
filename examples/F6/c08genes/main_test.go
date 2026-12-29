package main

import "testing"

func TestLastLetter(t *testing.T) {
	// ATG AAA TAA at the letters 2 to 10 of a strand of 12 letters
	f := openFrame{start: 1, codons: 2}
	if got := lastLetter(f, "+", 12); got != "+10" {
		t.Errorf("got %s", got)
	}
	// the same frame on the other strand ends at letter 3
	if got := lastLetter(f, "-", 12); got != "-3" {
		t.Errorf("got %s", got)
	}
}

func TestLongFalseFrame(t *testing.T) {
	_, dna, err := readFasta("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	other, err := reverseComplement(dna)
	if err != nil {
		t.Fatal(err)
	}
	// letters 16435 to 18129 on the other strand, inside gene J
	seen := false
	for shift := range 3 {
		for _, f := range openFrames(other, shift, 564) {
			if f.codons == 564 && lastLetter(f, "-", len(dna)) == "-16435" {
				seen = len(dna)-f.start == 18129
			}
		}
	}
	if !seen {
		t.Error("the false frame of 564 codons is not there")
	}
}
