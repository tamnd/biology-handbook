package main

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestCountByMonth(t *testing.T) {
	counts := countByMonth([]record{
		{"2023-03-17", "2"},
		{"2023-03-20", "12"},
		{"2023-07-01", "1"},
	})
	if counts["03"] != 2 || counts["07"] != 1 {
		t.Errorf("March %d, July %d, want 2 and 1", counts["03"], counts["07"])
	}
}

// The numbers that the chapter prints, on the real table.
func TestRealTable(t *testing.T) {
	records, err := readRecords("../../../data/F6/sparrow-records/extract/records.csv")
	if err != nil {
		t.Skip("the table of the handbook is not here")
	}
	counts := countByMonth(records)
	empty := 0
	for _, r := range records {
		if r.count == "" {
			empty++
		}
	}
	if len(records) != 1263 || empty != 180 || counts["03"] != 217 || counts["09"] != 16 {
		t.Errorf("%d records, %d without a count, March %d, September %d", len(records), empty, counts["03"], counts["09"])
	}
}

func TestFiles(t *testing.T) {
	dir := t.TempDir()
	svg, note := filepath.Join(dir, "a.svg"), filepath.Join(dir, "a.txt")
	if err := drawMonths(svg, map[string]int{"01": 3}); err != nil {
		t.Fatal(err)
	}
	if b, _ := os.ReadFile(svg); strings.Count(string(b), "<rect") != 12 {
		t.Error("the picture does not have 12 bars")
	}
	if err := writeTrail(note, svg); err != nil {
		t.Fatal(err)
	}
	if b, _ := os.ReadFile(note); strings.Count(string(b), "\n") != 3 {
		t.Error("the note does not have 3 lines")
	}
}
