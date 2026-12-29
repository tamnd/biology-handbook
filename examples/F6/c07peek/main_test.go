package main

import "testing"

func TestPeek(t *testing.T) {
	name := "../../../data/F6/penguins/extract/penguins-raw.csv"
	lines, err := peek(name, 0)
	if err != nil || lines != 345 {
		t.Errorf("got %d lines, %v; want 345", lines, err)
	}
	if _, err := peek("no-such-file.csv", 0); err == nil {
		t.Error("a file that is not there gave no error")
	}
}
