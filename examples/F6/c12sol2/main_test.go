package main

import "testing"

// One square in 4 steps, so size squares in 4 times size steps.
func TestHome(t *testing.T) {
	for _, size := range []int{6, 9, 14} {
		if got := home(size); got != 4*size {
			t.Errorf("size %d: got %d, want %d", size, got, 4*size)
		}
	}
}
