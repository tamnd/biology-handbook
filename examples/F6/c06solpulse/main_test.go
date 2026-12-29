package main

import "testing"

// region tests
func TestBeatsPerMinute(t *testing.T) {
	got, err := beatsPerMinute(45, 15)
	if err != nil {
		t.Fatal(err)
	}
	if got != 180 {
		t.Errorf("got %g; want 180", got)
	}
}

func TestNoTime(t *testing.T) {
	if got, err := beatsPerMinute(45, 0); err == nil {
		t.Errorf("got %g; want an error", got)
	}
}

// endregion
