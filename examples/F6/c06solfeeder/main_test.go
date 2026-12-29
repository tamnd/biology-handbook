package main

import "testing"

// region tests
func TestTotal(t *testing.T) {
	if got := total([]int{4, 1}); got != 5 {
		t.Errorf("got %d; want 5", got)
	}
}

func TestBusiestHour(t *testing.T) {
	if got := busiestHour([]int{1, 9, 3}); got != 7 {
		t.Errorf("got %d; want 7", got)
	}
}

func TestPercentBefore(t *testing.T) {
	if got := percentBefore([]int{1, 3}, 7); got != 25 {
		t.Errorf("got %g; want 25", got)
	}
}

// endregion
