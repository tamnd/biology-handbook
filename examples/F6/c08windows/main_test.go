package main

import (
	"math"
	"testing"
)

func TestHalves(t *testing.T) {
	_, dna, err := readFasta("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	half := len(dna) / 2
	left, err1 := gcFraction(dna[:half])
	right, err2 := gcFraction(dna[half:])
	if err1 != nil || err2 != nil {
		t.Fatal(err1, err2)
	}
	if math.Abs(left-0.5488) > 0.0001 || math.Abs(right-0.4483) > 0.0001 {
		t.Errorf("left %.4f, right %.4f", left, right)
	}
}
