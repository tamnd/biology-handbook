package main

import "testing"

func TestMean(t *testing.T) {
	got, err := mean([]float64{3750, 3800, 3250, 3450, 3650})
	if err != nil || got != 3580 {
		t.Errorf("got %g, %v; want 3580", got, err)
	}
	if _, err := mean(nil); err == nil {
		t.Error("the mean of no values gave no error")
	}
}
