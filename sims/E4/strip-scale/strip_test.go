package main

import (
	"math"
	"math/big"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

var ten = strip{10, 4540}

// near compares a length with a printed one, to half of its last digit.
func near(t *testing.T, what string, got, want, half float64) {
	t.Helper()
	if math.Abs(got-want) > half {
		t.Errorf("%s: %g, want %g", what, got, want)
	}
}

// The lengths that the volume prints. 300,000 years are 0.66 millimetres.
func TestLengthsOfTheVolume(t *testing.T) {
	near(t, "300,000 years, in mm", ten.fromEnd(0.3), 0.66, 0.005)
	near(t, "years in 1 mm", ten.years(), 454000, 1e-6)
	near(t, "4.54 million years, in mm", ten.fromEnd(4.54), 10, 1e-12)
	near(t, "454 million years, in mm", ten.fromEnd(454), 1000, 1e-9)
	near(t, "the start of the Cambrian, in m", ten.fromEnd(538.8)/1000, 1.19, 0.005)
	near(t, "the end of the Mesozoic, in cm", ten.fromEnd(66)/10, 14.5, 0.05)
	near(t, "the Earth, in mm", ten.fromEnd(4540), 10000, 1e-9)
	near(t, "today, in mm", ten.fromEnd(0), 0, 0)
}

// The same in fractions: 300,000 of 4,540,000,000 years on 10,000 mm are exactly
// 150/227 mm.
func TestInFractions(t *testing.T) {
	x := big.NewRat(300000, 4540000000)
	x.Mul(x, big.NewRat(10000, 1))
	if x.Cmp(big.NewRat(150, 227)) != 0 {
		t.Errorf("300,000 years are %s mm, want 150/227", x.RatString())
	}
	want, _ := x.Float64()
	near(t, "300,000 years, in mm", ten.fromEnd(0.3), want, 1e-15)
}

// Equal times have equal lengths wherever they lie, the lengths between the marks
// add up to the whole strip, and a strip of twice the length doubles each one.
func TestScaleIsEven(t *testing.T) {
	for age := 0.0; age <= 4530; age += 10 {
		near(t, "10 million years, in mm", ten.fromEnd(age+10)-ten.fromEnd(age), 10000.0/454, 1e-9)
		near(t, "a strip of 20 m", strip{20, 4540}.fromEnd(age), 2*ten.fromEnd(age), 1e-9)
	}
	sum := 0.0
	for i, e := range chart {
		next := 0.0
		if i+1 < len(chart) {
			next = chart[i+1].age
		}
		if next >= e.age {
			t.Errorf("%s is not older than the mark after it", e.name)
		}
		sum += ten.fromEnd(e.age) - ten.fromEnd(next)
	}
	near(t, "all parts, in mm", sum, 10000, 1e-8)
}

// The shares of the strip that a reader can check with a calculator: the time
// before the Cambrian is 88 percent of the strip, and all three eras after it
// share the last 12 percent.
func TestShares(t *testing.T) {
	near(t, "before the Cambrian", 1-ten.fromEnd(538.8)/10000, 0.881, 0.0005)
	near(t, "Paleozoic", (ten.fromEnd(538.8)-ten.fromEnd(251.902))/10000, 0.063, 0.0005)
	near(t, "Mesozoic", (ten.fromEnd(251.902)-ten.fromEnd(66))/10000, 0.041, 0.0005)
	near(t, "Cenozoic", ten.fromEnd(66)/10000, 0.0145, 0.0005)
}

func TestSize(t *testing.T) {
	for mm, want := range map[float64]string{
		10000: "10 m", 1186.78: "1.19 m", 999.9: "1 m", 145.37: "14.5 cm", 10: "1 cm", 9.996: "1 cm", 5.6828: "5.68 mm",
		0.6608: "0.661 mm", 0.02577: "0.0258 mm", 0.00022: "0.22 micrometres", 0: "0 mm", 40e6: "40 km",
	} {
		if got := size(mm); got != want {
			t.Errorf("%g mm is written %q, want %q", mm, got, want)
		}
	}
	if got := plain(1234567.5); got != "1,234,567.5" {
		t.Errorf("a number is written %q", got)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for _, line := range []string{"One millimetre is 454,000 years.", "0.661 mm", "1.19 m", "14.5 cm"} {
		if !strings.Contains(b.String(), line) {
			t.Errorf("the table does not hold %q", line)
		}
	}
	data, err := os.ReadFile(filepath.Join(dir, "strip.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.Count(string(data), "\n"); got != len(chart)+2 {
		t.Errorf("strip.csv has %d lines, want %d", got, len(chart)+2)
	}
	if _, err := os.ReadFile(filepath.Join(dir, "summary.json")); err != nil {
		t.Error(err)
	}
	b.Reset()
	if err := run([]string{"0.3", "the asteroid=66"}, &b); err != nil {
		t.Fatal(err)
	}
	if text := b.String(); !strings.Contains(text, "14.5 cm") || strings.Index(text, "the asteroid") > strings.Index(text, "your event") {
		t.Errorf("two events of the reader:\n%s", text)
	}
	for _, args := range [][]string{{"-length", "0"}, {"-earth", "NaN"}, {"5000"}, {"-1"}, {"old"}, {"NaN"}, {"x=-3"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
