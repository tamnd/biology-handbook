package main

import "testing"

func TestKnownShares(t *testing.T) {
	for dna, want := range map[string]float64{"TCGA": 0.5, "TAA": 0, "GCC": 1} {
		if got := gcShare(dna); got != want {
			t.Errorf("%s: got %g, want %g", dna, got, want)
		}
	}
}

// The fault that the chapter shows: small letters count as no G and no C.
func TestSmallLettersAreMissed(t *testing.T) {
	if a, b := gcShare("ACGCGTGGCATA"), gcShare("ACGCGTggcata"); a != 7.0/12 || b != 4.0/12 {
		t.Errorf("got %g and %g; the text says 7 and 4 of 12", a, b)
	}
}
