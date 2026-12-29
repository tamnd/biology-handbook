package main

import "testing"

func TestSmall(t *testing.T) {
	// a stop, ATG GCT ATG, a stop, and an ATG with no stop after it
	got := openFrames("TAAATGGCTATGTGAATGGCT", 0, 0)
	if len(got) != 1 || got[0].start != 3 || got[0].codons != 3 {
		t.Errorf("got %v", got)
	}
	if got := openFrames("CATGAAATAG", 1, 0); len(got) != 1 || got[0].codons != 2 {
		t.Errorf("frame 2: got %v", got)
	}
}

func TestLambda(t *testing.T) {
	_, dna, err := readFasta("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	other, err := reverseComplement(dna)
	if err != nil {
		t.Fatal(err)
	}
	want := []int{9, 14, 14, 13, 5, 12}
	for k := range 6 {
		strand := dna
		if k > 2 {
			strand = other
		}
		if got := len(openFrames(strand, k%3, 100)); got != want[k] {
			t.Errorf("reading %d: %d, want %d", k, got, want[k])
		}
	}
}
