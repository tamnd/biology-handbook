package main

import (
	"math"
	"testing"
)

func TestReadMasses(t *testing.T) {
	name := "../../../data/F6/penguins/extract/penguins-raw.csv"
	masses, err := readMasses(name)
	if err != nil {
		t.Fatal(err)
	}
	m, err := mean(masses)
	if err != nil || len(masses) != 342 || math.Abs(m-4201.75) > 0.01 {
		t.Errorf("got %d values, mean %g, %v", len(masses), m, err)
	}
}

func TestColumns(t *testing.T) {
	at := columns([]string{"plant", "day", "height"})
	if at["plant"] != 0 || at["height"] != 2 {
		t.Errorf("got %v", at)
	}
	if at["Height"] != 0 {
		t.Error("the text says that a wrong name gives 0")
	}
}
