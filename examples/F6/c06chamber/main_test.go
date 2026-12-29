package main

import "testing"

// region culture
// 1 mL of culture and 9 mL of water; 200 cells over 4 squares.
func TestCellsPerML(t *testing.T) {
	counts := []float64{52, 48, 55, 45}
	got, err := cellsPerML(counts, 1, 9)
	if err != nil {
		t.Fatal(err)
	}
	if got != 5000000 {
		t.Errorf("got %.0f cells in 1 mL; want 5000000", got)
	}
}

// endregion

// region small
// One cell over one square, and no water.
func TestOneCell(t *testing.T) {
	got, err := cellsPerML([]float64{1}, 1, 0)
	if err != nil {
		t.Fatal(err)
	}
	if got != 10000 {
		t.Errorf("got %.0f cells in 1 mL; want 10000", got)
	}
}

// endregion

func TestMean(t *testing.T) {
	if got, err := mean([]float64{52, 48, 55, 45}); err != nil || got != 50 {
		t.Errorf("mean = %g, %v; want 50, nil", got, err)
	}
	if _, err := mean(nil); err == nil {
		t.Error("mean of no values: want an error")
	}
}
