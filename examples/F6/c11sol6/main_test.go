package main

import "testing"

func TestDifference(t *testing.T) {
	got, err := difference([]float64{4, 6}, []float64{1, 2, 3})
	if err != nil || got != 3 {
		t.Errorf("difference is %v (%v), want 3", got, err)
	}
	if _, err := difference(nil, []float64{1}); err == nil {
		t.Error("no error for an empty group")
	}
}
