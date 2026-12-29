package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

var rest = body{uptake: 250, arterial: 200, venous: 150}

func off(got, want float64) float64 { return math.Abs(got/want - 1) }

// Worked by hand: 250 mL in a minute, divided by 200 - 150 = 50 mL in a litre,
// is 5 litres in a minute.
func TestByHand(t *testing.T) {
	if got := rest.output(); got != 5 {
		t.Errorf("the output is %g litres each minute, want 5", got)
	}
}

// circle is a body whose flow is known. The tissues hold blood that is well
// mixed. Fresh blood from the arteries flows in, the cells use oxygen, and the
// mixed blood flows out into the veins. It gives the oxygen in a litre of the
// blood of the veins after some minutes. The rule of Fick is not in it.
func circle(flow, volume, arterial, use, minutes float64) float64 {
	change := func(_ float64, y []float64) []float64 {
		return []float64{(flow*arterial - flow*y[0] - use) / volume}
	}
	n := int(math.Ceil(50 * minutes * flow / volume))
	return ode.Solve(change, 0, []float64{arterial}, minutes, n)[n].Y[0]
}

// The rule finds the flow that was put into the circle, for 60 bodies from
// rest to hard work, once the blood of the veins has come to its value.
func TestFindsTheTrueFlow(t *testing.T) {
	worst := 0.0
	for _, flow := range []float64{2, 5, 12, 25} {
		for _, volume := range []float64{1, 3, 5} {
			for _, difference := range []float64{10, 50, 90, 150, 199} {
				use := flow * difference
				venous := circle(flow, volume, 200, use, 30*volume/flow)
				worst = math.Max(worst, off(body{use, 200, venous}.output(), flow))
			}
		}
	}
	t.Logf("the largest difference is %.1e of the flow", worst)
	if worst > 1e-9 {
		t.Errorf("the largest difference is %g of the flow", worst)
	}
}

// The rule needs a steady state. The cells begin to use oxygen, and one time of
// passage (volume/flow) later the veins do not yet show all of it. The rule
// then gives flow/(1 - 1/e), which is 58 percent too much.
func TestNeedsASteadyState(t *testing.T) {
	venous := circle(5, 3, 200, 250, 3.0/5)
	got, want := body{250, 200, venous}.output(), 5/(1-1/math.E)
	t.Logf("one time of passage after the change the rule gives %.2f in place of 5", got)
	if off(got, want) > 1e-7 {
		t.Errorf("the rule gives %g, want %g", got, want)
	}
}

// Small errors spread by the known rule: the square of the relative spread of
// the answer is the sum of the squares for the uptake and for the difference.
// With 20 seeds and 100,000 repeats for each, the spread may be off by 4
// standard errors, 4/sqrt(200000) = 0.9 percent. A correct program would fail
// about once in 800 sets of seeds. An error of 0.1 percent keeps the bend of
// the rule out of the comparison.
func TestTheSpreadOfSmallErrors(t *testing.T) {
	const percent, n = 0.1, 100000
	want := math.Hypot(percent/100, rest.noise(percent)/rest.difference()) * rest.output()
	for seed := range uint64(20) {
		list := rest.repeat(percent, n, rand.New(rand.NewPCG(seed, 7)))
		mean, square := 0.0, 0.0
		for _, x := range list {
			mean += x / n
		}
		for _, x := range list {
			square += (x - mean) * (x - mean) / n
		}
		if e := off(math.Sqrt(square), want); e > 4/math.Sqrt(2*n) {
			t.Errorf("seed %d: the spread is %g, want %g", seed, math.Sqrt(square), want)
		}
	}
}

// With no error each repeat gives the same answer. One seed gives one result.
func TestSeed(t *testing.T) {
	for _, x := range rest.repeat(0, 100, rand.New(rand.NewPCG(1, 1))) {
		if x != 5 {
			t.Fatalf("with no error an answer is %g", x)
		}
	}
	var a, b, c strings.Builder
	for _, one := range []struct {
		w    *strings.Builder
		seed string
	}{{&a, "1"}, {&b, "1"}, {&c, "2"}} {
		if err := run([]string{"-seed", one.seed}, one.w); err != nil {
			t.Fatal(err)
		}
	}
	if a.String() != b.String() || a.String() == c.String() {
		t.Error("one seed must give one result, and another seed another one")
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"flow.csv": 61, "spread.csv": 7, "repeats.csv": 0, "result.txt": 0, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	if !strings.Contains(b.String(), "250 / 50 = 5.00 litres") {
		t.Errorf("the check is not in the text:\n%s", b.String())
	}
	for _, args := range [][]string{{"-venous", "200"}, {"-uptake", "0"}, {"-arterial", "NaN"}, {"-error", "9"}, {"-repeats", "1"}, {"-rate", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
