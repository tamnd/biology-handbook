package main

import (
	"math"
	"testing"
)

// The program is wrong on purpose: it gives the mean flipper
// length, 200.9 mm, in place of the mean body mass, 4201.8 g.
func TestFalseMean(t *testing.T) {
	name := "../../../data/F6/penguins/extract/penguins-raw.csv"
	masses, err := readMasses(name)
	if err != nil {
		t.Fatal(err)
	}
	m, err := mean(masses)
	if err != nil || len(masses) != 342 || math.Abs(m-200.92) > 0.01 {
		t.Errorf("got %d values, mean %g, %v", len(masses), m, err)
	}
}
