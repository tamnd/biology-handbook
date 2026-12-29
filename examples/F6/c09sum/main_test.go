package main

import (
	"math"
	"testing"
)

func TestWrongLetters(t *testing.T) {
	for scores, want := range map[string]float64{
		"":     0,
		"+":    0.1,
		"5":    0.01,
		"III+": 0.1003,
	} {
		if got := wrongLetters(scores); math.Abs(got-want) > 1e-9 {
			t.Errorf("%q: %g, want %g", scores, got, want)
		}
	}
}

func TestAllReads(t *testing.T) {
	reads, err := readFASTQ(
		"../../../data/F6/lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	all := 0.0
	for _, r := range reads {
		all += wrongLetters(r.scores)
	}
	if math.Abs(all-530.761) > 0.001 {
		t.Errorf("%g wrong letters, want 530.761", all)
	}
}
