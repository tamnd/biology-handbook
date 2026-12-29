package main

import (
	"encoding/csv"
	"math"
	"os"
	"strconv"
	"testing"
)

// Four points on one line, and three ways to get no line.
func TestFitLine(t *testing.T) {
	slope, start, err := fitLine([]float64{1, 2, 3, 6}, []float64{5, 7, 9, 15})
	if err != nil || math.Abs(slope-2) > 1e-12 || math.Abs(start-3) > 1e-12 {
		t.Errorf("got %g, %g, %v; want 2, 3", slope, start, err)
	}
	for _, c := range [][2][]float64{{{1, 2}, {1}}, {{}, {}}, {{4, 4}, {1, 2}}} {
		if _, _, err := fitLine(c[0], c[1]); err == nil {
			t.Errorf("fitLine(%v, %v) gave no error", c[0], c[1])
		}
	}
}

// The numbers typed into the program are those of the data folder.
func TestTypedTable(t *testing.T) {
	f, err := os.Open("../../../data/F6/aspen-quadrats/extract/species-area.csv")
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		t.Fatal(err)
	}
	xs, ys := []float64{}, []float64{}
	for _, r := range rows[1:] {
		x, err1 := strconv.ParseFloat(r[0], 64)
		y, err2 := strconv.ParseFloat(r[1], 64)
		if err1 != nil || err2 != nil {
			t.Fatal(r)
		}
		xs, ys = append(xs, math.Log(x)), append(ys, math.Log(y))
	}
	slope, start, err := fitLine(xs, ys)
	if err != nil || len(xs) != 19 {
		t.Fatal(len(xs), err)
	}
	t.Logf("slope %.6f, start %.6f", slope, start)
	if math.Abs(slope-0.33336) > 1e-5 || math.Abs(start-1.55897) > 1e-5 {
		t.Errorf("slope %.6f, start %.6f", slope, start)
	}
}
