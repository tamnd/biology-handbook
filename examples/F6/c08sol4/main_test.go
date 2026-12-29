package main

import (
	"strings"
	"testing"
)

func TestLeucinesOfJ(t *testing.T) {
	_, dna, err := readFasta("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	protein := translate(dna[15504:18903], codonTable())
	n := strings.Count(protein, "L")
	if n != 78 {
		t.Errorf("%d leucines", n)
	}
}
