package main

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

var (
	both     = effects{door: true, helper: true}
	onlyDoor = effects{door: true}
	onlyCAP  = effects{helper: true}
)

func cell(t *testing.T, text string) genotype {
	t.Helper()
	g, err := parse(text)
	if err != nil {
		t.Fatal(err)
	}
	return g
}

// The expected answers of these tests are written by hand, in the order of the
// flasks: no sugar, lactose, IPTG, glucose, both sugars, glucose and IPTG.
func checkRows(t *testing.T, e effects, rows map[string]string) {
	t.Helper()
	for text, want := range rows {
		var got []string
		for _, f := range flasks {
			got = append(got, product(cell(t, text), f, e, "lacZ").String())
		}
		if s := strings.Join(got, " "); s != want {
			t.Errorf("%s: %s, want %s", text, s, want)
		}
	}
}

// The table of the chapter, with its eight lines, and its exercise with the
// repressor that never lets go. "On" is high when there is no glucose.
func TestChapter(t *testing.T) {
	checkRows(t, both, map[string]string{
		"I+ O+ Z+":            "off high high off off low",
		"I- O+ Z+":            "high high high low low low",
		"I+ Oc Z+":            "high high high low low low",
		"I+ O+ Z-":            "off off off off off off",
		"I- O+ Z+ / I+ O+ Z-": "off high high off off low",
		"I+ Oc Z+ / I+ O+ Z-": "high high high low low low",
		"I+ Oc Z- / I+ O+ Z+": "off high high off off low",
		"I- Oc Z- / I+ O+ Z+": "off high high off off low",
		"Is O+ Z+":            "off off off off off off",
		"Is O+ Z+ / I+ O+ Z-": "off off off off off off",
		"Is Oc Z+ / I+ O+ Z+": "high high high low low low",
	})
}

// Other faults. Without the carrier lactose does not come in, but IPTG does.
// Without the promoter nothing is read. Without CAP nothing is ever high.
func TestOtherFaults(t *testing.T) {
	checkRows(t, both, map[string]string{
		"Y-": "off off high off off low",
		"P-": "off off off off off off",
		"C-": "off low low off off low",
	})
}

// The two effects of glucose apart. When glucose only shuts the door, it has no
// hold on a cell without repressor or with IPTG, as Inada, Kimata and Aiba found
// in 1996. When it only stops CAP, a healthy cell reads its genes a little on
// both sugars.
func TestEffectsOfGlucose(t *testing.T) {
	checkRows(t, onlyDoor, map[string]string{
		"I+ O+ Z+": "off high high off off high",
		"I- O+ Z+": "high high high high high high",
	})
	checkRows(t, onlyCAP, map[string]string{
		"I+ O+ Z+": "off high high off low low",
		"I- O+ Z+": "high high high low low low",
	})
}

// In all partial diploids with one broken and one healthy repressor gene, the
// cell does the same as with two healthy genes: 2 orders of the pair times 16
// times 16 kinds of the rest. In those with one operator that cannot be held
// beside a working promoter and lacZ, lacZ is high in each flask without
// glucose: 6 of the 48 pieces are of this kind, so 48*48 - 42*42 = 540 cells.
func TestTwoRules(t *testing.T) {
	for _, e := range []effects{both, onlyDoor, onlyCAP} {
		if same, all := oneBrokenRepressor(e); all != 512 || same != all {
			t.Errorf("one broken repressor gene: %d of %d, want 512 of 512", same, all)
		}
		if on, all := brokenOperator(e); all != 540 || on != all {
			t.Errorf("operator beside lacZ: %d of %d, want 540 of 540", on, all)
		}
	}
}

// The repressor travels: when the two repressor genes change places, nothing
// changes. The operator does not: when the two operators change places, some
// cells do change. The order of the two pieces never matters.
func TestWhatTravels(t *testing.T) {
	changed := 0
	diploids(func(g genotype) {
		repressors, operators := genotype{g[0], g[1]}, genotype{g[0], g[1]}
		repressors[0].i, repressors[1].i = g[1].i, g[0].i
		operators[0].o, operators[1].o = g[1].o, g[0].o
		moved := false
		for _, f := range flasks {
			for _, show := range []string{"lacZ", "lacY", "message"} {
				now := product(g, f, both, show)
				if got := product(repressors, f, both, show); got != now {
					t.Errorf("%c: %s in %s goes from %s to %s when lacI changes places", g, show, f.name, now, got)
				}
				if got := product(genotype{g[1], g[0]}, f, both, show); got != now {
					t.Errorf("%c: %s in %s goes from %s to %s when the DNAs change places", g, show, f.name, now, got)
				}
				moved = moved || product(operators, f, both, show) != now
			}
		}
		if moved {
			changed++
		}
	})
	if changed == 0 {
		t.Error("no cell feels it when the operators change places")
	}
}

// A cell without a working lacZ still makes the message when IPTG is there.
func TestShow(t *testing.T) {
	g := cell(t, "Z-")
	for show, want := range map[string]level{"lacZ": off, "lacY": high, "message": high} {
		if got := product(g, flasks[2], both, show); got != want {
			t.Errorf("Z- on IPTG, %s: %s, want %s", show, got, want)
		}
	}
}

func TestOutput(t *testing.T) {
	for _, args := range [][]string{nil, {"-genes", "I- O+ Z+ / I+ O+ Z-"}} {
		var screen strings.Builder
		folder := t.TempDir()
		if err := run(append([]string{"-out", folder}, args...), &screen); err != nil {
			t.Fatal(err)
		}
		if !strings.Contains(screen.String(), "glu+lac") {
			t.Errorf("the output of %v has no row or column for both sugars", args)
		}
		for _, name := range []string{"result.txt", "table.csv", "summary.json"} {
			if _, err := os.Stat(filepath.Join(folder, name)); err != nil {
				t.Error(err)
			}
		}
	}
}

func TestBadFlags(t *testing.T) {
	var screen strings.Builder
	for _, args := range [][]string{{"-glucose", "none"}, {"-show", "lacA"}, {"-genes", "I"}, {"-genes", "I+ X+"}, {"-genes", "Oc Zc"},
		{"-genes", "I+ I-"}, {"-genes", "I+ /"}, {"-genes", " "}, {"-genes", "I+ / I+ / I+"}} {
		if err := run(args, &screen); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
