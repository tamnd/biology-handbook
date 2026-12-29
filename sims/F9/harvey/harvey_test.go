package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// 70 strokes a minute of 70 mL are 4.9 L in one minute, 294 L in one hour and
// 7,056 L in one day. The numbers are whole millilitres, so nothing is rounded.
func TestOneHour(t *testing.T) {
	for _, c := range []struct{ minutes, want float64 }{{1, 4.9}, {60, 294}, {24 * 60, 7056}} {
		if got := litres(70, 70, c.minutes); got != c.want {
			t.Errorf("%g minutes: %g L, want %g", c.minutes, got, c.want)
		}
	}
}

// Harvey prints four sums for 1,000 strokes in half an hour (chapter 9 of the
// book of 1628, in the English of Robert Willis, 1847).
func TestHarveysOwnSums(t *testing.T) {
	for _, c := range []struct{ drachms, pounds, ounces int }{{1, 10, 5}, {2, 20, 10}, {4, 41, 8}, {8, 83, 4}} {
		if p, o := pharmacy(1000 * c.drachms); p != c.pounds || o != c.ounces {
			t.Errorf("%d drachms: %d pounds %d ounces, want %d and %d", c.drachms, p, o, c.pounds, c.ounces)
		}
	}
}

// Blood is not made on the way and not lost: half as much at twice as many
// strokes is the same flow, and 60 minutes together are one hour.
func TestTheSumAddsUp(t *testing.T) {
	for _, strokes := range []float64{33, 70, 160} {
		for _, stroke := range []float64{3.7, 70, 120} {
			hour := litres(strokes, stroke, 60)
			if got := litres(2*strokes, stroke/2, 60); math.Abs(got-hour) > 1e-12*hour {
				t.Errorf("%g strokes of %g mL: %g L, want %g", 2*strokes, stroke/2, got, hour)
			}
			sum := 0.0
			for range 60 {
				sum += litres(strokes, stroke, 1)
			}
			if math.Abs(sum-hour) > 1e-12*hour {
				t.Errorf("60 single minutes give %g L, want %g", sum, hour)
			}
		}
	}
}

// The smallest stroke that the program prints sends out the blood of the body
// in exactly one hour: 5 L in 4,200 strokes are 1.19 mL at each stroke.
func TestTheSmallestStroke(t *testing.T) {
	if got := litres(70, 5000.0/4200, 60); math.Abs(got-5) > 1e-12 {
		t.Errorf("%g L in one hour, want 5", got)
	}
	var b strings.Builder
	if err := run(nil, &b); err != nil {
		t.Fatal(err)
	}
	for _, want := range []string{"With only 1.19 mL", "294", "in 61 seconds"} {
		if !strings.Contains(b.String(), want) {
			t.Errorf("the text does not have %q", want)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"flow.csv": 63, "harvey1628.csv": 6, "result.txt": 0, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	// With a tiny stroke the argument does not hold, and the program does not
	// say that it does.
	b.Reset()
	if err := run([]string{"-stroke", "0.5"}, &b); err != nil {
		t.Fatal(err)
	}
	if strings.Contains(b.String(), "must come back") {
		t.Error("0.5 mL at each stroke is less than the blood of the body in one hour, but the program draws the conclusion")
	}
	for _, args := range [][]string{{"-strokes", "0"}, {"-stroke", "-1"}, {"-blood", "0"}, {"-food", "NaN"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
