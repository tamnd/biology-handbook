package main

import "testing"

// region test
// Maize, base 10 °C. The plant stands still in the cold night and
// grows in the day, so the cold may not take warmth away.
func TestDegreeDaysColdNight(t *testing.T) {
	got := degreeDays(4, 20, 10)
	if got != 5 {
		t.Errorf("degreeDays(4, 20, 10) = %g; want 5", got)
	}
}

// endregion

func TestDegreeDaysOtherDays(t *testing.T) {
	if got := degreeDays(12, 24, 10); got != 8 {
		t.Errorf("warm day: got %g; want 8", got)
	}
	if got := degreeDays(2, 8, 10); got != 0 {
		t.Errorf("cold day: got %g; want 0", got)
	}
}
