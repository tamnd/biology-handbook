package main

import "testing"

func TestCountMissing(t *testing.T) {
	name := "../../../data/F6/penguins/extract/penguins-raw.csv"
	rows, err := readAll(name)
	if err != nil {
		t.Fatal(err)
	}
	got := countMissing(rows)
	if got[2] != 0 || got[11] != 2 || got[13] != 11 || got[16] != 290 {
		t.Errorf("got %v", got)
	}
}
