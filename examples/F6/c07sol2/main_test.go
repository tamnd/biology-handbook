package main

import (
	"math"
	"testing"
)

const raw = "../../../data/F6/penguins/extract/penguins-raw.csv"

func TestReadPenguins(t *testing.T) {
	birds, skipped, err := readPenguins(raw)
	if err != nil {
		t.Fatal(err)
	}
	if len(birds) != 342 || len(skipped) != 2 {
		t.Errorf("%d kept, %d left out", len(birds), len(skipped))
	}
	want := `line 5: left out, flipper length is "NA"`
	if len(skipped) > 0 && skipped[0] != want {
		t.Errorf("got %q, want %q", skipped[0], want)
	}
	means := meanBy(birds)
	for species, mass := range map[string]float64{
		"Adelie": 3700.66, "Chinstrap": 3733.09, "Gentoo": 5076.02,
	} {
		if math.Abs(means[species]-mass) > 0.01 {
			t.Errorf("%s: %g g, want %g g", species, means[species], mass)
		}
	}
}

func TestMeanBy(t *testing.T) {
	birds := []penguin{{"Adelie", 0, 3000}, {"Adelie", 0, 4000}, {"Gentoo", 0, 5000}}
	got := meanBy(birds)
	if len(got) != 2 || got["Adelie"] != 3500 || got["Gentoo"] != 5000 {
		t.Errorf("got %v", got)
	}
}

func TestMessy(t *testing.T) {
	birds, skipped, err := readPenguins("messy.csv")
	if err != nil || len(birds) != 3 || len(skipped) != 5 {
		t.Errorf("%d kept, %d left out, %v", len(birds), len(skipped), err)
	}
}

func TestColumns(t *testing.T) {
	if _, err := columns([]string{"Species", "Body Mass (g)"}); err == nil {
		t.Error("a missing column gave no error")
	}
}
