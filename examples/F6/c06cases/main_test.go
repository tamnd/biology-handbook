package main

import (
	"math"
	"testing"
)

// region table
// shareCase is one row of the table: a name, the letters, and the
// share of G and C that we counted by hand.
type shareCase struct {
	name string
	dna  string
	want float64
}

func TestGCFractionTable(t *testing.T) {
	cases := []shareCase{
		{"start codon", "ATG", 1.0 / 3},
		{"stop codon", "TAA", 0},
		{"codon of alanine", "GCC", 1},
		{"telomere", "TTAGGG", 0.5},
	}
	for _, c := range cases {
		t.Run(c.name, func(t *testing.T) {
			got, err := gcFraction(c.dna)
			if err != nil {
				t.Fatalf("%s gives an error: %v", c.dna, err)
			}
			if math.Abs(got-c.want) > 1e-9 {
				t.Errorf("%s: got %.3f, want %.3f",
					c.dna, got, c.want)
			}
		})
	}
}

// endregion

// region refuse
func TestGCFractionRefuses(t *testing.T) {
	for _, dna := range []string{"", "GATNACA", "GAUUACA"} {
		got, err := gcFraction(dna)
		if err == nil {
			t.Errorf("%q: got %g, want an error", dna, got)
		}
	}
}

// endregion
