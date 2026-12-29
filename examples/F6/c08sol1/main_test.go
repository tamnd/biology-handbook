package main

import (
	"strings"
	"testing"
)

func TestFiveSites(t *testing.T) {
	_, dna, err := readFasta("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(dna, "GAATTC"); n != 5 {
		t.Errorf("%d sites", n)
	}
}
