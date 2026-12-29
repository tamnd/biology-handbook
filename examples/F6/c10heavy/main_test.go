package main

import "testing"

func TestNoGentooOutside(t *testing.T) {
	birds, _, err := readPenguins("../../../data/F6/penguins/extract/penguins-raw.csv")
	if err != nil {
		t.Fatal(err)
	}
	n := 0
	for _, b := range birds {
		if b.species == "Gentoo" && b.mass >= 3500 && b.mass < 6500 {
			n++
		}
	}
	if n != 123 {
		t.Errorf("%d Gentoo in the rows, want 123", n)
	}
}
