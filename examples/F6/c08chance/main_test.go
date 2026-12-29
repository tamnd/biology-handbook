package main

import (
	"math"
	"testing"
)

func TestLambdaHas67(t *testing.T) {
	_, dna, err := readFasta("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	n, err := countLong(dna, 100)
	if n != 67 || err != nil {
		t.Errorf("got %d, %v", n, err)
	}
}

// With the four letters equally common a stop comes on average at
// codon 64/3. Here the first stop of each reading is looked for.
func TestMeanToTheFirstStop(t *testing.T) {
	const rounds = 20000
	random := newRandom()
	sum := 0
	for range rounds {
		for {
			sum++
			codon := string([]byte{"ACGT"[random.IntN(4)], "ACGT"[random.IntN(4)], "ACGT"[random.IntN(4)]})
			if codon == "TAA" || codon == "TAG" || codon == "TGA" {
				break
			}
		}
	}
	mean := float64(sum) / rounds
	if math.Abs(mean-64.0/3) > 0.6 {
		t.Errorf("mean %.2f, want about %.2f", mean, 64.0/3)
	}
}
