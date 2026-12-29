package main

import "testing"

func TestTenPieces(t *testing.T) {
	dna, n := "ATGGCTTGGTAA", 0
	for i := 0; i+3 <= len(dna); i++ {
		n++
	}
	if n != 10 {
		t.Errorf("%d pieces", n)
	}
}
