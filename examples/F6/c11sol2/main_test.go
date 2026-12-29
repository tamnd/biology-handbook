package main

import "testing"

func TestMedian(t *testing.T) {
	odd, err := median([]float64{9, 1, 5})
	if err != nil || odd != 5 {
		t.Errorf("odd: %g, %v; want 5", odd, err)
	}
	even, err := median([]float64{9, 1, 5, 6})
	if err != nil || even != 5.5 {
		t.Errorf("even: %g, %v; want 5.5", even, err)
	}
	if _, err := median(nil); err == nil {
		t.Error("the median of no values gave no error")
	}
}
