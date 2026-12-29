package main

import (
	"math"
	"testing"
)

func Example() {
	main()
	// Output:
	// 09:00  520000 cells per mL
	// 12:00  2100000 cells per mL
	// noon over morning: 4.04
}

func TestOneCell(t *testing.T) {
	if d := cellsPerMl(1, 1); math.Abs(d-10000) > 1e-6 {
		t.Errorf("one cell: %v, want 10000", d)
	}
	if d := cellsPerMl(37, 20); math.Abs(d-7.4e6) > 1e-3 {
		t.Errorf("37 cells, 20 times: %v, want 7400000", d)
	}
}
