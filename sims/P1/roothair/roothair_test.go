package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so each test makes one run for each case.

const phosphate = 0.00864 // mm² for each day

var bean = root{radius: 0.145, hairs: 49, length: 0.5, hairRadius: 0.005}

// The check of the plan: ten times the distance takes one hundred times as long.
// The boxes have the same width for each distance, so the far layer is cut into
// ten times as many of them and the two runs are not copies of each other. The
// times also agree with the exact solution. The near layer has 20 boxes, and the
// limit is 5 parts in 1,000.
func TestTenTimesTheDistance(t *testing.T) {
	for _, d := range []float64{phosphate, 1, 86.4} {
		near, far := halfTime(d, 0.1, 0.005), halfTime(d, 1, 0.005)
		t.Logf("D = %g: %.5g and %.5g days, ratio %.3f; exact %.5g and %.5g", d, near, far, far/near, exactHalfTime(d, 0.1), exactHalfTime(d, 1))
		if math.Abs(far/near/100-1) > 5e-3 {
			t.Errorf("D = %g: ten times the distance takes %g times as long", d, far/near)
		}
		for l, got := range map[float64]float64{0.1: near, 1: far} {
			if want := exactHalfTime(d, l); math.Abs(got/want-1) > 5e-3 {
				t.Errorf("D = %g, %g mm: %g days, and the exact time is %g", d, l, got, want)
			}
		}
	}
	if got := exactHalfTime(1, 1); math.Abs(got-0.19674) > 1e-4 {
		t.Errorf("the exact half time is %g L²/D, want 0.1967", got)
	}
}

// Nothing is lost: what is left and what was taken add up to the start, for the
// flat layer and for the root with and without hairs. Only the rounding of the
// steps is left, below 1e-11 of the total.
func TestNothingIsLost(t *testing.T) {
	flat := newSoil(phosphate, 0.005, 0, 40)
	bare := bean
	bare.hairs = 0
	for name, s := range map[string]*soil{"flat": flat, "bare": bare.inSoil(phosphate, 5, 0.005), "hairy": bean.inSoil(phosphate, 5, 0.005)} {
		s.follow(5)
		left, start := s.left()
		t.Logf("%s: taken %.6g, left %.6g, start %.6g", name, s.taken(), left, start)
		if math.Abs((left+s.taken())/start-1) > 1e-11 {
			t.Errorf("%s: %g left and %g taken of %g", name, left, s.taken(), start)
		}
		for i, c := range s.inside {
			if c < 0 || c > 1+1e-12 {
				t.Fatalf("%s: box %d has %g", name, i, c)
			}
		}
	}
}

// A bare root against the exact solution for a cylinder in soil without end. For
// short times T = D t/radius² the nutrient taken by each mm² of surface is
// radius (2 sqrt(T/pi) + T/2 - T^1.5/(6 sqrt pi) + T²/16), from the series of
// Carslaw and Jaeger for the flow. The next term is of the size T^2.5, 0.002 at
// T = 0.08. The limit is 5 parts in 1,000.
func TestBareRoot(t *testing.T) {
	bare := root{radius: 0.145}
	for _, T := range []float64{0.02, 0.05, 0.08} {
		days := T * bare.radius * bare.radius / phosphate
		s := bare.inSoil(phosphate, days, 0.0005)
		s.follow(days)
		want := 2 * math.Pi * bare.radius * bare.radius * (2*math.Sqrt(T/math.Pi) + T/2 - math.Pow(T, 1.5)/(6*math.Sqrt(math.Pi)) + T*T/16)
		t.Logf("T = %g: %.5g, exact %.5g", T, s.taken(), want)
		if math.Abs(s.taken()/want-1) > 5e-3 {
			t.Errorf("T = %g: the root took %g, want %g", T, s.taken(), want)
		}
	}
}

// The rule for the hairs against a simulation of one hair in its own cylinder of
// soil, cut into rings. When the flow has settled, the nutrient falls by the same
// part in each day, and this part is the pull of the rule. The rule takes the
// loss to be even over the cylinder. This is not exactly so, and the limit is 5
// percent.
func TestOneHair(t *testing.T) {
	for _, r := range []float64{bean.radius, bean.radius + bean.length/2, bean.radius + bean.length} {
		share := bean.share(r)
		rule := pull(phosphate, share, bean.hairRadius)
		box := bean.hairRadius / 5
		s := newSoil(phosphate, box, bean.hairRadius, int(math.Round((share-bean.hairRadius)/box)))
		s.follow(1 / rule)
		a, _ := s.left()
		s.follow(0.5 / rule)
		b, _ := s.left()
		got := math.Log(a/b) / (0.5 / rule)
		t.Logf("%.3f mm from the middle of the root, share %.4f mm: %.4g a day, rule %.4g", r, share, got, rule)
		if math.Abs(got/rule-1) > 0.05 {
			t.Errorf("share %g mm: the hair takes %g a day, and the rule says %g", share, got, rule)
		}
	}
}

// Hairs help in each of these cases, longer and denser hairs help more, and hairs
// of the length zero change nothing.
func TestHairsHelp(t *testing.T) {
	taken := func(k root) float64 {
		s := k.inSoil(phosphate, 5, 0.005)
		s.follow(5)
		return s.taken()
	}
	bare := bean
	bare.hairs = 0
	last := taken(bare)
	if zero := (root{0.145, 49, 0, 0.005}); taken(zero) != last {
		t.Errorf("hairs of the length zero: %g, and %g without hairs", taken(zero), last)
	}
	for _, length := range []float64{0.1, 0.2, 0.5, 0.8} {
		k := bean
		k.length = length
		if now := taken(k); now <= last {
			t.Errorf("hairs of %g mm take %g, and shorter ones %g", length, now, last)
		} else {
			last = now
		}
	}
	thin, dense := bean, bean
	thin.hairs, dense.hairs = 10, 100
	if a, b, c := taken(thin), taken(bean), taken(dense); !(a < b && b < c) {
		t.Errorf("10, 49 and 100 hairs take %g, %g and %g", a, b, c)
	}
}

// Rings of half the width change the nutrient taken by less than 5 parts in
// 1,000, so the rings are thin enough.
func TestThinnerRings(t *testing.T) {
	bare := bean
	bare.hairs = 0
	for _, k := range []root{bare, bean} {
		a, b := k.inSoil(phosphate, 5, 0.005), k.inSoil(phosphate, 5, 0.0025)
		a.follow(5)
		b.follow(5)
		t.Logf("%g hairs: %.6g and %.6g", k.hairs, a.taken(), b.taken())
		if math.Abs(a.taken()/b.taken()-1) > 5e-3 {
			t.Errorf("%g hairs: %g, and with thinner rings %g", k.hairs, a.taken(), b.taken())
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"distance.csv": 6, "taken.csv": 53, "profile.csv": 0, "summary.json": 0} {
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
	for _, args := range [][]string{{"-mode", "x"}, {"-d", "0"}, {"-days", "NaN"}, {"-hairs", "5000"}, {"-hairs", "-1"}, {"-d", "900", "-days", "900"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
