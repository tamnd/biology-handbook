package main

import (
	"os"
	"strings"
	"testing"
)

// The program is wrong on purpose: it counts the name line and the
// ends of the lines too. The right numbers are 48502 and 12334.
func TestCountsTooMuch(t *testing.T) {
	data, err := os.ReadFile("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	dna := string(data)
	if len(dna) != 49375 || strings.Count(dna, "A") != 12335 {
		t.Errorf("%d signs, %d A", len(dna), strings.Count(dna, "A"))
	}
}
