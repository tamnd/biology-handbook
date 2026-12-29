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

var seaLevel = air{pressure: 760, oxygen: 0.21, carbon: 40, quotient: 0.8}

// Worked by hand: 0.21 times (760 - 47) is 149.73 mmHg, 40/0.8 is 50 mmHg, and
// 99.73 mmHg are left. Hendrix and Burns (2024) print 99.7 for these numbers.
// The full rule takes away 40 times (0.21 + 0.79/0.8) = 47.9 and leaves 101.83.
func TestSeaLevel(t *testing.T) {
	if got := seaLevel.alveoli(); math.Abs(got-99.73) > 1e-9 {
		t.Errorf("the short rule gives %g mmHg, want 99.73", got)
	}
	if got := seaLevel.full(); math.Abs(got-101.83) > 1e-9 {
		t.Errorf("the full rule gives %g mmHg, want 101.83", got)
	}
}

// lung is a lung as a bag of gas that is well mixed, at one pressure and one
// volume. Fresh air flows in, the blood takes up oxygen and gives off carbon
// dioxide, nitrogen does neither, and what is too much flows out. It gives the
// pressures of the three gases after some minutes. No rule for the alveoli is
// in it. The flow of fresh air is chosen so that carbon dioxide ends at the
// value of a: the outflow carries all of it away.
func lung(a air) (oxygen, carbon, nitrogen float64) {
	const uptake, volume = 250.0, 2500.0 // mL each minute, mL
	dry := a.pressure - vapour
	given := a.quotient * uptake
	outflow := given * dry / a.carbon
	inflow := outflow + uptake - given
	change := func(_ float64, y []float64) []float64 {
		return []float64{
			(inflow*a.oxygen - outflow*y[0] - uptake) / volume,
			(given - outflow*y[1]) / volume,
			(inflow*(1-a.oxygen) - outflow*y[2]) / volume,
		}
	}
	const n = 2000
	end := ode.Solve(change, 0, []float64{a.oxygen, 0, 1 - a.oxygen}, 40*volume/outflow, n)[n].Y
	return end[0] * dry, end[1] * dry, end[2] * dry
}

// The full rule is what a lung comes to by itself. The three gases together
// fill the pressure that water vapour leaves.
func TestALungComesToTheFullRule(t *testing.T) {
	worst := 0.0
	for _, pressure := range []float64{400, 760, 1500} {
		for _, oxygen := range []float64{0.21, 0.4, 1} {
			for _, carbon := range []float64{20, 40, 60} {
				for _, quotient := range []float64{0.7, 0.8, 1, 1.1} {
					a := air{pressure, oxygen, carbon, quotient}
					if a.full() <= 0 {
						continue
					}
					o, c, n := lung(a)
					worst = math.Max(worst, math.Abs(o-a.full()))
					if math.Abs(c-carbon) > 1e-9 || math.Abs(o+c+n-(pressure-vapour)) > 1e-9 {
						t.Errorf("%+v: carbon dioxide %g, all gases %g", a, c, o+c+n)
					}
				}
			}
		}
	}
	t.Logf("the largest difference from the full rule is %.1e mmHg", worst)
	if worst > 1e-9 {
		t.Errorf("the largest difference is %g mmHg", worst)
	}
}

// The short rule leaves out F times CO2 times (1 - R)/R. That is 2.1 mmHg at
// sea level, and nothing when R is 1.
func TestTheShortRule(t *testing.T) {
	if got := seaLevel.full() - seaLevel.alveoli(); math.Abs(got-2.1) > 1e-9 {
		t.Errorf("the rules differ by %g mmHg, want 2.1", got)
	}
	even := seaLevel
	even.quotient = 1
	if got := even.full() - even.alveoli(); math.Abs(got) > 1e-9 {
		t.Errorf("with the quotient 1 the rules differ by %g mmHg", got)
	}
}

// The summit of Everest, 8,848 m. West and co-workers (1983) measured 253 mmHg
// of air and 7.5 mmHg of alveolar carbon dioxide there, and give 35 mmHg of
// alveolar oxygen for a quotient of 0.85.
func TestSummitOfEverest(t *testing.T) {
	pressure := pressureAt(8848)
	got := air{253, 0.21, 7.5, 0.85}.full()
	t.Logf("the equation gives %.1f mmHg of air, and the full rule %.1f mmHg of oxygen", pressure, got)
	if math.Abs(pressure-253) > 2.53 {
		t.Errorf("the pressure is %g mmHg, more than 1 percent from 253", pressure)
	}
	if math.Abs(got-35) > 0.5 {
		t.Errorf("alveolar oxygen is %g mmHg, want 35", got)
	}
	if with40 := (air{253, 0.21, 40, 0.8}).full(); with40 > 0 {
		t.Errorf("with 40 mmHg of carbon dioxide %g mmHg are left, want none", with40)
	}
}

// Less air pressure, more carbon dioxide or a smaller quotient leave less
// oxygen in the alveoli.
func TestDirections(t *testing.T) {
	for name, a := range map[string]air{"pressure": {600, 0.21, 40, 0.8}, "co2": {760, 0.21, 50, 0.8}, "quotient": {760, 0.21, 40, 0.7}} {
		if a.alveoli() >= seaLevel.alveoli() || a.full() >= seaLevel.full() {
			t.Errorf("%s: %g and %g mmHg are not below the values at sea level", name, a.alveoli(), a.full())
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"heights.csv": 93, "carbon.csv": 78, "result.txt": 0, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	if !strings.Contains(b.String(), "149.7 - 40 / 0.8 = 99.7 mmHg") {
		t.Errorf("the check is not in the text:\n%s", b.String())
	}
	b.Reset()
	if err := run([]string{"-height", "8848"}, &b); err != nil || !strings.Contains(b.String(), "no pressure is below zero") {
		t.Errorf("on the summit with 40 mmHg of carbon dioxide: %v\n%s", err, b.String())
	}
	for _, args := range [][]string{{"-pressure", "0"}, {"-oxygen", "0"}, {"-co2", "NaN"}, {"-quotient", "8"}, {"-height", "-5"}, {"-height", "10", "-pressure", "760"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
