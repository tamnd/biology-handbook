package main

import "testing"

func TestTally(t *testing.T) {
	records := tally([]source{{"a", "CC BY 4.0", 3}, {"b", "CC BY-NC 4.0", 2}, {"c", "CC BY 4.0", 4}})
	if records["CC BY 4.0"] != 7 || records["CC BY-NC 4.0"] != 2 {
		t.Error(records)
	}
}

func TestRealTable(t *testing.T) {
	sources, err := readSources("../../../data/F6/sparrow-records/extract/datasets.csv")
	if err != nil {
		t.Skip("the table of the handbook is not here")
	}
	records := tally(sources)
	if len(sources) != 6 || records["CC BY 4.0"] != 1263 || records["CC BY-NC 4.0"] != 81 {
		t.Error(len(sources), records)
	}
}
