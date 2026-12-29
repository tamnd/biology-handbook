package main

import (
	"strings"
	"testing"
)

func TestShade(t *testing.T) {
	if got := shade(0, 20); got != "rgb(239 246 255)" {
		t.Error(got)
	}
	if got := shade(20, 20); got != "rgb(30 58 138)" {
		t.Error(got)
	}
	var w strings.Builder
	drawBees(&w)
	if n := strings.Count(w.String(), "<rect"); n != 50 {
		t.Errorf("%d squares, want 50", n)
	}
}
