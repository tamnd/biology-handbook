package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so each test makes one run for each case.

var standard = setting{days: 60, light: 12, seed: 0.4, rate: 15, upkeep: 0.02}

var settings = []setting{
	standard,
	{60, 0, 0.4, 15, 0.02}, // always dark: the plant starves
	{60, 24, 0.4, 15, 0.02},
	{200, 16, 2, 40, 0.05},
	{30, 12, 0.001, 0, 0},
	{120, 8, 0.4, 3, 0.03},
}

// The check of the plan: 44 g of carbon dioxide and 18 g of water make 30 g of
// sugar units and 32 g of oxygen, and each kind of atom is on both sides.
func TestTheRule(t *testing.T) {
	const mole = 1_000_000_000 // in nmol
	got := [4]float64{grams(mole, carbonDioxide), grams(mole, water), grams(mole, sugarUnit), grams(mole, oxygen)}
	if got != [4]float64{44, 18, 30, 32} {
		t.Errorf("one mole gives %v g, want 44 and 18 in, 30 and 32 out", got)
	}
	left := atoms{carbonDioxide.c + water.c, carbonDioxide.h + water.h, carbonDioxide.o + water.o}
	right := atoms{sugarUnit.c + oxygen.c, sugarUnit.h + oxygen.h, sugarUnit.o + oxygen.o}
	if left != right {
		t.Errorf("atoms %v on the left and %v on the right", left, right)
	}
}

// The account closes on each day with no rounding at all. The flows come from
// the two reactions, and the gain comes from the stores, the free sugar and the
// tissue. The days must also join: each day starts with what the last one left.
func TestEachDayCloses(t *testing.T) {
	n := 0
	for _, s := range settings {
		account := s.grow()
		last := s.seedling().dry()
		for i, d := range account {
			n++
			if d.gap() != 0 {
				t.Errorf("%+v, day %d: a gap of %d ng", s, i+1, d.gap())
			}
			if d.before != last {
				t.Errorf("%+v, day %d starts with %d nmol, and the day before ended with %d", s, i+1, d.before, last)
			}
			if d.made < 0 || d.lightUsed < 0 || d.darkUsed < 0 {
				t.Errorf("%+v, day %d: a flow is below zero: %+v", s, i+1, d.flow)
			}
			last = d.after
		}
	}
	t.Logf("%d days of %d plants close to 0 ng", n, len(settings))
}

// A leak of one molecule in 10^9 mol must show, or the check above says nothing.
func TestALeakIsSeen(t *testing.T) {
	d := standard.grow()[40]
	d.darkUsed++
	if d.gap() == 0 {
		t.Error("one nmol of sugar went missing, and the account still closes")
	}
}

// Worked by hand: with no light and no upkeep all stores go into growth, 75
// parts of 100 become tissue and 25 are respired. A seed of 1 g has 0.9 g of
// stores. After a long time the plant has 0.1 + 0.675 = 0.775 g, and 0.225 g of
// sugar gave 0.33 g of carbon dioxide. In each hour the program rounds to one
// nmol, 30 ng, so the limit is 1e-4 g.
func TestSeedInTheDarkByHand(t *testing.T) {
	account := setting{days: 100, light: 0, seed: 1, rate: 15, upkeep: 0}.grow()
	var total flow
	for _, d := range account {
		total.add(d.flow)
	}
	dry, gas := grams(account[len(account)-1].after, sugarUnit), grams(total.used(), carbonDioxide)
	t.Logf("%d days: %.6f g of dry plant, %.6f g of carbon dioxide", len(account), dry, gas)
	if math.Abs(dry-0.775) > 1e-4 || math.Abs(gas-0.33) > 1e-4 || total.made != 0 {
		t.Errorf("dry mass %g g, carbon dioxide %g g, sugar made %d; want 0.775, 0.33 and 0", dry, gas, total.made)
	}
}

// A few leaves do not shade each other: 1 mg of tissue has 0.0125 m² for each g,
// so 0.0000125 m² of leaf, and takes 15 µmol times 3600 s times this area =
// 0.675 µmol in an hour. A closed cover of leaves comes to the limit 15*3600*
// 0.05/0.7 = 3857 µmol. The shade changes the first number by less than 1 in
// 10,000.
func TestLeavesByHand(t *testing.T) {
	mg := int64(math.Round(nano / 1000 / 30))
	if got := float64(standard.leafSugar(mg)) / 1000; math.Abs(got/0.675-1) > 2e-4 {
		t.Errorf("1 mg of tissue makes %g µmol, want 0.675", got)
	}
	if got := float64(standard.leafSugar(1e6*mg)) / 1000; math.Abs(got/(15*3600*0.05/0.7)-1) > 1e-6 {
		t.Errorf("a closed cover makes %g µmol, want 3857", got)
	}
}

// Before the leaves open the plant gets lighter each day. In the dark it never
// gets heavier. Respiration goes on in each hour of light and of dark.
func TestDayAndNight(t *testing.T) {
	account := standard.grow()
	for i, d := range account {
		if i < leafDay && (d.made != 0 || d.after >= d.before) {
			t.Errorf("day %d: the leaves are closed, and the plant goes from %d to %d nmol", i+1, d.before, d.after)
		}
		for h, f := range d.hours {
			if f.used() <= 0 {
				t.Errorf("day %d, hour %d: no respiration", i+1, h)
			}
			if !standard.lit(h) && f.made != 0 {
				t.Errorf("day %d, hour %d: sugar is made in the dark", i+1, h)
			}
		}
	}
	dark := setting{60, 0, 0.4, 15, 0.02}.grow()
	if len(dark) == 60 {
		t.Error("the plant in the dark did not starve")
	}
	for i, d := range dark {
		if d.after >= d.before {
			t.Errorf("in the dark, day %d: the plant does not get lighter", i+1)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"daily.csv": 62, "hourly.csv": 26, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
		kept, err := os.ReadFile(filepath.Join("out", name))
		if err != nil || string(kept) != string(data) {
			t.Errorf("out/%s is not the output of the program (%v)", name, err)
		}
	}
	if err := run([]string{"-light", "0"}, &b); err != nil || !strings.Contains(b.String(), "no sugar left") {
		t.Errorf("no word of the starved plant: %v", err)
	}
	for _, args := range [][]string{{"-days", "0"}, {"-light", "7"}, {"-light", "26"}, {"-seed", "NaN"}, {"-rate", "-1"}, {"-upkeep", "2"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
