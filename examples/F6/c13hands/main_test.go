package main

import "testing"

func TestCountFound(t *testing.T) {
	genome, words, err := readFiles(
		"../../../data/F6/lambda-genome/extract/lambda.fasta",
		"../../../data/F6/lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	for _, workers := range []int{1, 3, 8} {
		if n := countFound(genome, words, workers); n != 835 {
			t.Errorf("%d workers: %d found, want 835", workers, n)
		}
	}
}

func TestIsThere(t *testing.T) {
	// TGTAA stands on the other strand of GATTACA.
	for word, want := range map[string]bool{"TTAC": true, "TGTAA": true, "GGG": false} {
		if got := isThere("GATTACA", word); got != want {
			t.Errorf("%s: %t", word, got)
		}
	}
}
