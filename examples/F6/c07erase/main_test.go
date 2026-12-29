package main

import (
	"os"
	"path/filepath"
	"testing"
)

// The program is wrong on purpose: os.Create empties the file.
func TestCountRowsErases(t *testing.T) {
	name := filepath.Join(t.TempDir(), "copy.csv")
	if err := os.WriteFile(name, []byte("a,b\n1,2\n"), 0o644); err != nil {
		t.Fatal(err)
	}
	n, err := countRows(name)
	if err != nil || n != 0 {
		t.Errorf("got %d rows, %v; the text says 0", n, err)
	}
	left, err := os.ReadFile(name)
	if err != nil || len(left) != 0 {
		t.Errorf("%d bytes left, %v; the text says 0", len(left), err)
	}
}
