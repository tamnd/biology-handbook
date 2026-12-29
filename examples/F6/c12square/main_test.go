package main

import "testing"

func TestLives(t *testing.T) {
	for n := range 9 {
		if got, want := lives(true, n), n == 2 || n == 3; got != want {
			t.Errorf("alive with %d: got %v, want %v", n, got, want)
		}
		if got, want := lives(false, n), n == 3; got != want {
			t.Errorf("empty with %d: got %v, want %v", n, got, want)
		}
	}
}
