package main

import "testing"

func TestDiffer(t *testing.T) {
	if got := differ("GATTACA", "GACTACT"); got != 2 {
		t.Errorf("%d, want 2", got)
	}
}
