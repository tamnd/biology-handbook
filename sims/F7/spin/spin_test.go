package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so each test makes one run for each case.

var (
	standard = tube{radius: 8, depth: 2, rpm: 3000}
	sugar    = liquid{heavier: 70, viscosity: 2}
)

// The rule of the textbooks: the relative force is 1.118e-5 times the radius in
// cm times the square of the turns per minute. The factor is rounded to four
// digits, so the two may differ by 0.0005/1.118, which is 4.5e-4.
func TestRelativeForce(t *testing.T) {
	for _, radius := range []float64{3, 8, 25} {
		for _, rpm := range []float64{60, 3000, 14000, 100000} {
			got := tube{radius: radius, depth: 1, rpm: rpm}.force(radius)
			want := 1.118e-5 * radius * rpm * rpm
			if math.Abs(got/want-1) > 4.5e-4 {
				t.Errorf("%g cm and %g per minute: %g times gravity, the rule gives %g", radius, rpm, got, want)
			}
		}
	}
}

// Worked by hand: a ball of 1 µm that is 70 kg per cubic metre heavier than a
// liquid of 2 mPa s falls under gravity at 1e-12*70*9.80665/(18*0.002) =
// 1.907e-8 metres per second, 1.65 mm in a day. At a relative force of 1 the
// push of the rotor is the same.
func TestOneGravityByHand(t *testing.T) {
	got := sugar.coefficient(particle{"middle", 1}) * gravity
	if math.Abs(got/1.907e-8-1) > 1e-3 {
		t.Errorf("the ball falls at %g m/s, want 1.907e-8", got)
	}
	if day := got * 86400 * 1000; math.Abs(day-1.65) > 0.01 {
		t.Errorf("the ball falls %g mm in a day, want 1.65", day)
	}
}

// Twice the speed gives four times the force and needs a quarter of the time,
// for each size and at each moment.
func TestTwiceTheSpeed(t *testing.T) {
	fast := standard
	fast.rpm *= 2
	if q := fast.force(8) / standard.force(8); math.Abs(q-4) > 1e-12 {
		t.Errorf("twice the speed gives %g times the force", q)
	}
	for _, p := range particles {
		a, b := rate(sugar, standard, p), rate(sugar, fast, p)
		if q := clearing(a, standard) / clearing(b, fast); math.Abs(q-4) > 1e-12 {
			t.Errorf("%s: the times differ by a factor of %g", p.name, q)
		}
		for _, share := range []float64{0.01, 0.1, 0.5, 0.9} {
			seconds := share * clearing(a, standard)
			x, y := pellet(a, standard, seconds), pellet(b, fast, seconds/4)
			if math.Abs(x-y) > 1e-12 {
				t.Errorf("%s: %g in the pellet after %g s, and %g at twice the speed after a quarter", p.name, x, seconds, y)
			}
		}
	}
}

// The equation has the exact solution r = start exp(rate t). The numerical
// solution must agree to 1e-7 of the depth, for a short and for a long way to the bottom.
func TestExactSolution(t *testing.T) {
	worst := 0.0
	for _, one := range []tube{standard, {8, 0.1, 3000}, {8, 7.9, 3000}, {5, 5, 20000}} {
		k := rate(sugar, one, particles[1])
		end := clearing(k, one)
		for i := 1; i < 200; i++ {
			seconds := end * float64(i) / 200
			want := one.bottom() * (1 - math.Exp(-k*seconds)) / one.depth
			worst = math.Max(worst, math.Abs(pellet(k, one, seconds)-want))
		}
		if got := pellet(k, one, end*0.999); got >= 1 {
			t.Errorf("%+v: all are down before the time %g s", one, end)
		}
		if got := pellet(k, one, end*1.001); got != 1 {
			t.Errorf("%+v: only %g are down after the time %g s", one, got, end)
		}
	}
	t.Logf("the largest error of a share is %.1e", worst)
	if worst > 1e-7 {
		t.Errorf("a share is wrong by %g", worst)
	}
}

// A tenth of the diameter needs a hundred times the time.
func TestSize(t *testing.T) {
	a, b := rate(sugar, standard, particles[1]), rate(sugar, standard, particles[2])
	if q := clearing(b, standard) / clearing(a, standard); math.Abs(q-100) > 1e-9 {
		t.Errorf("the small particle needs %g times as long as the middle one, want 100", q)
	}
}

// The share in the pellet never falls with time and is never above one, and a
// larger particle is never behind a smaller one.
func TestOrder(t *testing.T) {
	last := [3]float64{}
	for s := 1.0; s < 2e5; s *= 1.3 {
		before := 1.0
		for i, p := range particles {
			x := pellet(rate(sugar, standard, p), standard, s)
			if x < last[i] || x > before {
				t.Errorf("%s after %g s: share %g, earlier %g, larger particle %g", p.name, s, x, last[i], before)
			}
			last[i], before = x, x
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(b.String(), "805 times gravity") {
		t.Errorf("the report has no relative force of 805:\n%s", b.String())
	}
	data, err := os.ReadFile(filepath.Join(dir, "course.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(string(data), "\n"); n != 123 {
		t.Errorf("course.csv has %d lines, want 123", n)
	}
	if _, err := os.Stat(filepath.Join(dir, "summary.json")); err != nil {
		t.Error(err)
	}
	for _, args := range [][]string{{"-rpm", "0"}, {"-radius", "NaN"}, {"-depth", "9"}, {"-minutes", "-1"}, {"-heavier", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
