package main

import (
	"math"
	"testing"
)

// The README of the data gives 26.57 for the last letter.
func TestLastLetter(t *testing.T) {
	reads, err := readFASTQ(
		"../../../data/F6/lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	sum := 0.0
	for _, r := range reads {
		if len(r.scores) != readLength {
			t.Fatalf("a read of %d letters", len(r.scores))
		}
		sum += float64(r.scores[readLength-1]) - 33
	}
	mean := sum / float64(len(reads))
	if math.Abs(mean-26.57) > 0.005 {
		t.Errorf("mean %g, want 26.57", mean)
	}
}
