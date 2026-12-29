package main

import "testing"

func TestDegreeDaysColdNight(t *testing.T) {
	got := degreeDays(4, 20, 10)
	if got != 5 {
		t.Errorf("degreeDays(4, 20, 10) = %g; want 5", got)
	}
}
