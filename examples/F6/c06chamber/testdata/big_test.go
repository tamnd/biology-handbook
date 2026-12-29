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
