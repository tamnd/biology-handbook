package main

import (
	"strings"
	"testing"
)

func TestDrawPlant(t *testing.T) {
	var w strings.Builder
	drawPlant(&w, []reading{{8, 150}})
	for _, want := range []string{
		`<circle cx="300" cy="50" r="4"/>`,
		`<text x="51" y="54" text-anchor="end">150</text>`,
		`<text x="60" y="218" text-anchor="middle">0</text>`,
		`>time, days</text>`, `>height, mm</text>`,
	} {
		if strings.Count(w.String(), want) != 1 {
			t.Errorf("no %s in\n%s", want, w.String())
		}
	}
	if n := strings.Count(w.String(), "<text"); n != 11 {
		t.Errorf("%d pieces of text, want 11", n)
	}
}
