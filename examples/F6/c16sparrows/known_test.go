package main

import "testing"

// region known
func TestRecordWithoutCount(t *testing.T) {
	counts := countByMonth([]record{
		{"2023-05-02", "4"},
		{"2023-05-02", ""}, // seen, and nobody wrote how many
	})
	if counts["05"] != 2 {
		t.Errorf("May: got %d records, want 2", counts["05"])
	}
}

// endregion
