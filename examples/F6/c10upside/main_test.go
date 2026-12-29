package main

import (
	"strings"
	"testing"
)

// The planted fault: a taller plant gets a larger y, and so a
// lower place on the paper.
func TestUpsideDown(t *testing.T) {
	var w strings.Builder
	drawPlant(&w, []reading{{2, 5}, {8, 150}})
	want := `<circle cx="120" cy="45" r="4"/>` + "\n" +
		`<circle cx="300" cy="190" r="4"/>` + "\n"
	if w.String() != want {
		t.Errorf("got\n%s", w.String())
	}
	if right := place(150, 0, 160, 200, 40); right != 50 {
		t.Errorf("the repaired y is %g, want 50", right)
	}
}
