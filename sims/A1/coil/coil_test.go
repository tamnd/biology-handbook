package main

import (
	"encoding/csv"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"testing"
)

// The model has no chance in it, so each test makes one run for each case. A
// number of Go has about 16 digits, and a result may be off by the rounding of
// a few steps: 1e-12 of its value. A test that has another limit says why.
const rounding = 1e-12

func off(got, want float64) float64 { return math.Abs(got/want - 1) }

// The distance from the axis after one more full turn is W times the distance
// before, at each angle. The test takes 8 values of W, 4 of D and 3 of T, and
// 72 angles in each of 5 turns. It measures the distance from x and y and does
// not read it from the point. The same holds for the height and for the radius
// of the tube.
func TestTurnMultipliesByW(t *testing.T) {
	worst, cases := 0.0, 0
	for _, w := range []float64{1.01, 1.2, 1.5, 2, 3, 20, 1000, 10000} {
		for _, d := range []float64{0, 0.1, 0.5, 0.9} {
			for _, tr := range []float64{0, 1.5, 8} {
				s := shape{w, d, tr}
				for i := range 5 * 72 {
					turn := float64(i)/72 - 5
					a, b := s.at(turn), s.at(turn+1)
					worst = max(worst, off(math.Hypot(b.x, b.y)/math.Hypot(a.x, a.y), w), off(b.radius/a.radius, w))
					if tr > 0 {
						worst = max(worst, off(b.z/a.z, w))
					}
					// The two points lie on one side of the axis, at one angle.
					turned := math.Remainder(math.Atan2(b.y, b.x)-math.Atan2(a.y, a.x), 2*math.Pi)
					if math.Abs(turned) > 1e-9 {
						t.Fatalf("%v: the angle changes by %g in a full turn", s, turned)
					}
					cases++
				}
			}
		}
	}
	t.Logf("%d pairs of points, the largest error is %.1e of the value", cases, worst)
	if worst > rounding {
		t.Errorf("the largest error is %g, more than %g", worst, rounding)
	}
}

// A shell grows a little at a time and does not know W. When it grows in each
// of n equal steps of a turn by the same factor, it has grown by W after the
// turn, from each start. The test makes 3,600 steps in a turn, so the rounding
// adds up: the result may be off by 1e-11.
func TestSmallStepsMakeOneTurn(t *testing.T) {
	const n = 3600
	for _, s := range shells {
		factor := s.at(1.0/n).distance / s.at(0).distance
		for _, start := range []float64{-1, -0.77, -0.25} {
			grown := s.at(start).distance
			for range n {
				grown *= factor
			}
			if e := off(grown, s.at(start+1).distance); e > 1e-11 {
				t.Errorf("%s: %d steps from turn %g give a distance that is off by %g", s.name, n, start, e)
			}
		}
	}
}

// D and T come back when they are measured on the shell by their definition:
// the inner margin over the outer margin, and the way along the axis over the
// way out from it.
func TestMeasuredDAndT(t *testing.T) {
	for _, s := range shells {
		for _, turn := range []float64{0, -0.3, -0.8} {
			a, b := s.at(turn-0.1), s.at(turn)
			if d := (b.distance - b.radius) / (b.distance + b.radius); math.Abs(d-s.D) > rounding {
				t.Errorf("%s: D measured %g, want %g", s.name, d, s.D)
			}
			if tr := (b.z - a.z) / (b.distance - a.distance); math.Abs(tr-s.T) > rounding*(1+s.T)*10 {
				t.Errorf("%s: T measured %g, want %g", s.name, tr, s.T)
			}
		}
		if last := s.at(0); off(last.distance+last.radius, 1) > rounding {
			t.Errorf("%s: the last opening ends at %g, want 1", s.name, last.distance+last.radius)
		}
	}
}

// The turns of a flat coil overlap when D is below 1/W, and there is a gap
// when D is above it. Papers on ammonites draw this line as W = 1/D. The test
// takes 60 values of W from 1.05 to 4, with D at 1/W and 0.001 to each side.
func TestFlatTurnsTouchAtOneOverW(t *testing.T) {
	for i := range 60 {
		w := 1.05 + 0.05*float64(i)
		limit := shape{w, 0, 0}.flatLimit()
		for _, c := range []struct {
			d    float64
			want string
		}{{limit - 0.001, "overlap"}, {limit, "touch"}, {limit + 0.001, "gap"}} {
			if c.d >= 1 {
				continue
			}
			if got := (shape{w, c.d, 0}).contact(); got != c.want {
				t.Errorf("W = %g, D = %g: %s, want %s", w, c.d, got, c.want)
			}
		}
	}
}

// The centre line climbs at a constant angle, so its length has an exact
// value. The test adds up the straight pieces between points, 3,600 in a turn.
// A piece of a circle that turns by h is longer than its straight line by the
// share h*h/24, which is 1.3e-7 here. A curve that also grows has a further
// share of the same order, (ln W)^2 in place of (2 pi)^2, so the limit is 1e-6.
func TestLengthOfTheCentreLine(t *testing.T) {
	const n = 3600
	for _, s := range shells {
		sum := 0.0
		for i := range n {
			a, b := s.at(float64(i)/n-1), s.at(float64(i+1)/n-1)
			sum += math.Hypot(math.Hypot(b.x-a.x, b.y-a.y), b.z-a.z)
		}
		if e := off(sum, s.length(-1, 0)); e > 1e-6 {
			t.Errorf("%s: the length of one turn is %g, want %g, off by %g", s.name, sum, s.length(-1, 0), e)
		}
	}
}

// The turn of W also holds in the file that the figures read. The file has six
// digits, so a distance may be off by 5 in a million, and a ratio of two
// distances by 1e-5.
func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	rows := read(t, filepath.Join(dir, "centre.csv"))
	at := map[string][][]string{}
	for _, r := range rows[1:] {
		at[r[0]] = append(at[r[0]], r)
	}
	if len(at) != len(shells) {
		t.Errorf("centre.csv has %d shells, want %d", len(at), len(shells))
	}
	pairs := 0
	for _, s := range shells {
		line := at[s.name]
		if want := int(s.turns*36) + 1; len(line) != want {
			t.Errorf("%s has %d points, want %d", s.name, len(line), want)
			continue
		}
		for i := 0; i+36 < len(line); i++ {
			before := math.Hypot(value(t, line[i][3]), value(t, line[i][4]))
			after := math.Hypot(value(t, line[i+36][3]), value(t, line[i+36][4]))
			if off(after/before, s.W) > 1e-5 {
				t.Errorf("%s, row %d: one turn multiplies the distance by %g, want %g", s.name, i, after/before, s.W)
			}
			pairs++
		}
	}
	t.Logf("%d pairs of rows in centre.csv", pairs)
	if got := len(read(t, filepath.Join(dir, "shells.csv"))); got != len(shells)+1 {
		t.Errorf("shells.csv has %d rows, want %d", got, len(shells)+1)
	}
	for _, name := range []string{"section.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, name)); err != nil {
			t.Error(err)
		}
	}
}

func TestBadFlags(t *testing.T) {
	var b strings.Builder
	for _, args := range [][]string{{"-w", "1"}, {"-w", "NaN"}, {"-d", "1"}, {"-d", "-0.1"}, {"-t", "-1"}, {"-turns", "0"}, {"-steps", "2"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}

func read(t *testing.T, path string) [][]string {
	t.Helper()
	f, err := os.Open(path)
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	r := csv.NewReader(f)
	r.Comment = '#'
	rows, err := r.ReadAll()
	if err != nil {
		t.Fatal(err)
	}
	return rows
}

func value(t *testing.T, s string) float64 {
	t.Helper()
	x, err := strconv.ParseFloat(s, 64)
	if err != nil {
		t.Fatal(err)
	}
	return x
}
