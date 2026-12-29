package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

// The model has no chance in it, so each test makes one run for each case.

var standard = loop{load: 2, leak: 0.5, gain: 3.5}

func off(got, want float64) float64 { return math.Abs(got/want - 1) }

// cases gives many loops: loads that warm and that cool, small and large leaks
// and gains.
func cases() []loop {
	var list []loop
	for _, load := range []float64{-5, -0.1, 0.3, 2, 40} {
		for _, leak := range []float64{0.01, 0.5, 3} {
			for _, gain := range []float64{0, 0.2, 3.5, 100, 1000} {
				list = append(list, loop{load, leak, gain})
			}
		}
	}
	return list
}

// The error that remains is the load divided by the sum of leak and gain. The
// program finds it by waiting, so this compares two ways to one number.
func TestTheErrorThatRemains(t *testing.T) {
	worst := 0.0
	for _, l := range cases() {
		worst = math.Max(worst, off(l.remains(), l.load/(l.leak+l.gain)))
	}
	t.Logf("%d loops: the largest difference is %.1e of the value", len(cases()), worst)
	if worst > 1e-10 {
		t.Errorf("the largest difference is %g of the value", worst)
	}
}

// Worked by hand: 2/(0.5 + 3.5) = 0.5 °C with the answer, and 2/0.5 = 4 °C
// without it.
func TestByHand(t *testing.T) {
	if got := standard.remains(); off(got, 0.5) > 1e-10 {
		t.Errorf("with the answer %g °C remain, want 0.5", got)
	}
	if got := (loop{2, 0.5, 0}).remains(); off(got, 4) > 1e-10 {
		t.Errorf("without an answer %g °C remain, want 4", got)
	}
}

// More gain leaves a smaller error, on the side to which the load pushes, and
// never zero. The test doubles the gain 9 times, from 1 to 512.
func TestMoreGainNeverGivesZero(t *testing.T) {
	for _, load := range []float64{-2, 2} {
		before := math.Inf(1)
		for i := range 10 {
			l := loop{load, 0.5, math.Pow(2, float64(i))}
			x := l.remains() * load / 2
			if !(x > 0 && x < before) {
				t.Errorf("load %g, gain %g: the distance is %g after %g", load, l.gain, x, before)
			}
			before = x
		}
	}
}

// The heat ledger: what the load brought in is what leaked out, what the
// answer took out and what is still there. The test adds up the two flows
// beside the temperature.
func TestTheLedger(t *testing.T) {
	for _, l := range cases() {
		flows := func(_ float64, y []float64) []float64 {
			return []float64{l.change(0, y[:1])[0], l.leak * y[0], l.gain * y[0]}
		}
		hours := 5 / (l.leak + l.gain)
		end := ode.Solve(flows, 0, []float64{0, 0, 0}, hours, 250)[250].Y
		if e := off(end[0]+end[1]+end[2], l.load*hours); e > 1e-12 {
			t.Errorf("%+v: the ledger is off by %g of the load", l, e)
		}
	}
}

// With no load the distance falls as e^(-(leak + gain)t). So each hour takes
// away the same share, from any start.
func TestTheWayBack(t *testing.T) {
	for _, l := range cases() {
		if l.load < 0 {
			continue // the way back does not know which load there was
		}
		if want := math.Ln2 / (l.leak + l.gain); off(l.half(), want) > 1e-8 {
			t.Errorf("%+v: half of the way takes %g hours, want %g", l, l.half(), want)
		}
	}
	quiet := loop{0, standard.leak, standard.gain}
	for _, start := range []float64{-2, 0.1, 3} {
		points := quiet.solve(start, 2, 8)
		for i := 1; i < len(points); i++ {
			if share := points[i].Y[0] / points[i-1].Y[0]; off(share, math.Exp(-4*0.25)) > 1e-8 {
				t.Errorf("from %g °C, quarter hour %d leaves the share %g", start, i, share)
			}
		}
	}
}

// The whole course agrees with the exact solution: a rise to load/(leak + gain)
// and then a fall.
func TestTheCourse(t *testing.T) {
	for _, l := range []loop{standard, {2, 0.5, 0}, {-3, 0.1, 1}} {
		s := l.leak + l.gain
		top := l.load / s * (1 - math.Exp(-6*s))
		for _, p := range l.follow(6, 6, 120) {
			want := l.load / s * (1 - math.Exp(-p.T*s))
			if p.T > 6 {
				want = top * math.Exp(-(p.T-6)*s)
			}
			if math.Abs(p.Y[0]-want) > 1e-8*math.Abs(l.load/s) {
				t.Fatalf("%+v: at %g hours the distance is %g, want %g", l, p.T, p.Y[0], want)
			}
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"course.csv": 243, "gains.csv": 8, "result.txt": 0, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	if !strings.Contains(b.String(), "2 / (0.5 + 3.5) = 0.500 °C") {
		t.Errorf("the check is not in the text:\n%s", b.String())
	}
	if err := run([]string{"-load", "0"}, &b); err != nil {
		t.Error(err)
	}
	for _, args := range [][]string{{"-leak", "0"}, {"-gain", "-1"}, {"-load", "NaN"}, {"-on", "0"}, {"-off", "1000"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
