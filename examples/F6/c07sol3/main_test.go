package main

import "testing"

func TestGroupMeans(t *testing.T) {
	name := "../../../data/F6/penguins/extract/penguins-raw.csv"
	rows, err := readAll(name)
	if err != nil {
		t.Fatal(err)
	}
	n, means := groupMeans(rows)
	all := 0
	for _, k := range n {
		all += k
	}
	if all != 333 || len(means) != 6 {
		t.Errorf("%d birds in %d groups, want 333 in 6", all, len(means))
	}
}
