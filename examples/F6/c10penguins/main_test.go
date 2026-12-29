package main

import (
	"strings"
	"testing"
)

const raw = "../../../data/F6/penguins/extract/penguins-raw.csv"

func TestOneMarkForEachBird(t *testing.T) {
	birds, _, err := readPenguins(raw)
	if err != nil {
		t.Fatal(err)
	}
	var w strings.Builder
	drawPicture(&w, birds)
	for species, n := range map[string]int{
		"Adelie": 151, "Chinstrap": 68, "Gentoo": 123,
	} {
		// The key holds one mark more.
		if got := strings.Count(w.String(), mark[species]); got != n+1 {
			t.Errorf("%s: %d marks, want %d", species, got, n+1)
		}
	}
	x := axis{"", 170, 235, 60, 385, nil}
	if got := place(x, 181); got != 115 {
		t.Errorf("181 mm stands at %g, want 115", got)
	}
}

func TestCrowded(t *testing.T) {
	birds := []penguin{{"a", 1, 1}, {"b", 1, 1}, {"a", 1, 2}}
	if got := crowded(birds); got != 2 {
		t.Errorf("got %d, want 2", got)
	}
}

func TestInsideTheAxes(t *testing.T) {
	birds, _, err := readPenguins(raw)
	if err != nil {
		t.Fatal(err)
	}
	for _, b := range birds {
		if b.flipper < 170 || b.flipper > 235 || b.mass < 2500 || b.mass > 6500 {
			t.Errorf("%v lies outside the axes", b)
		}
	}
}
