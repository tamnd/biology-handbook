package main

import (
	"math"
	"os"
	"path/filepath"
	"testing"
)

const raw = "../../../data/F6/penguins/extract/penguins-raw.csv"

func TestSlopeOfPenguins(t *testing.T) {
	flipper, mass, err := readBirds(raw)
	if err != nil {
		t.Fatal(err)
	}
	if len(flipper) != 342 || len(mass) != 342 {
		t.Fatalf("%d flippers and %d masses", len(flipper), len(mass))
	}
	slope, start, err := fitLine(flipper, mass)
	if err != nil {
		t.Fatal(err)
	}
	// The values of lm in R 4.6.2.
	if math.Abs(slope-49.6856) > 1e-4 || math.Abs(start+5780.83) > 0.01 {
		t.Errorf("slope %v, start %v", slope, start)
	}
}

func TestFitLineByHand(t *testing.T) {
	slope, start, err := fitLine([]float64{1, 2, 3}, []float64{3, 5, 7})
	if err != nil || math.Abs(slope-2) > 1e-9 || math.Abs(start-1) > 1e-9 {
		t.Errorf("slope %v, start %v, error %v", slope, start, err)
	}
	if _, _, err := fitLine([]float64{4, 4}, []float64{1, 2}); err == nil {
		t.Error("equal xs gave no error")
	}
}

func TestMissingColumn(t *testing.T) {
	name := filepath.Join(t.TempDir(), "t.csv")
	if err := os.WriteFile(name, []byte("a,b\n1,2\n"), 0o644); err != nil {
		t.Fatal(err)
	}
	if _, _, err := readBirds(name); err == nil {
		t.Error("a table without the columns gave no error")
	}
}
