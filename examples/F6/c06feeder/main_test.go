package main

import "testing"

// The three planted faults give these wrong answers.
func TestPlantedFaults(t *testing.T) {
	visits := []int{0, 3, 9, 14, 8, 5, 2, 1}
	if got := total(visits); got != 42 {
		t.Errorf("total: got %d; the fault is hidden here, want 42", got)
	}
	if got := total([]int{4}); got != 0 {
		t.Errorf("total of one hour: got %d; the fault gives 0", got)
	}
	if got := busiestHour(visits); got != 11 {
		t.Errorf("busiest: got %d; the fault gives 11", got)
	}
	if got := percentBefore(visits, 9); got != 40 {
		t.Errorf("percent: got %g; the fault gives 40", got)
	}
}
