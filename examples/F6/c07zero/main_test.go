package main

import (
	"encoding/csv"
	"math"
	"os"
	"testing"
)

func TestTwoMeans(t *testing.T) {
	zero, left := twoMeans([]string{"3750", "3800", "3250", "NA"})
	if zero != 2700 || left != 3600 {
		t.Errorf("got %g and %g, want 2700 and 3600", zero, left)
	}
}

// The means of the whole table that the text gives.
func TestWholeTable(t *testing.T) {
	name := "../../../data/F6/penguins/extract/penguins-raw.csv"
	file, err := os.Open(name)
	if err != nil {
		t.Fatal(err)
	}
	defer file.Close()
	rows, err := csv.NewReader(file).ReadAll()
	if err != nil {
		t.Fatal(err)
	}
	var cells []string
	for _, row := range rows[1:] {
		cells = append(cells, row[12])
	}
	zero, left := twoMeans(cells)
	if math.Abs(zero-4177.33) > 0.01 || math.Abs(left-4201.75) > 0.01 {
		t.Errorf("got %g and %g, want 4177.33 and 4201.75", zero, left)
	}
}
