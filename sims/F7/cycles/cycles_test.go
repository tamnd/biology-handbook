package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// Each test starts its own random numbers with a fixed seed, so it gives the
// same result each time.
func newRNG() *rand.Rand { return rand.New(rand.NewPCG(7, 9)) }

// The mean after n cycles is N(1 + p)^n. The test uses 4,000 tubes for each of
// 18 cases. The mean of so many tubes has a standard error of the spread
// divided by the root of 4,000, and it may be off by 4 of these. With p = 1
// nothing is left to chance, and the number is exact.
func TestMean(t *testing.T) {
	rng := newRNG()
	const tubes = 4000
	for _, p := range []float64{0.5, 0.9, 1} {
		for _, start := range []int64{1, 10, 1000} {
			courses := many(rng, start, p, 25, tubes)
			for _, n := range []int{3, 25} {
				mean, _ := meanAndSpread(after(courses, n))
				want := expected(start, p, n)
				limit := 4*expectedSpread(start, p, n)/math.Sqrt(tubes) + 1e-9
				if math.Abs(mean/want-1) > limit {
					t.Errorf("p %g, start %d, %d cycles: mean %g, want %g", p, start, n, mean, want)
				}
			}
		}
	}
}

// The spread between tubes is known too. For 4,000 tubes the measured spread
// has an error of about 1.2 percent for a bell curve and a little more for the
// skewed numbers from one molecule. The limit is 8 percent. So one molecule at
// the start gives a spread that is the root of 1,000 = 31.6 times as large as
// from 1,000 molecules.
func TestSpread(t *testing.T) {
	rng := newRNG()
	spread := map[int64]float64{}
	for _, start := range []int64{1, 10, 1000} {
		mean, sd := meanAndSpread(after(many(rng, start, 0.9, 25, 4000), 25))
		spread[start] = sd / mean
		want := expectedSpread(start, 0.9, 25)
		t.Logf("start %d: spread %.4f of the mean, by the formula %.4f", start, sd/mean, want)
		if math.Abs(sd/mean/want-1) > 0.08 {
			t.Errorf("start %d: spread %g, want %g", start, sd/mean, want)
		}
	}
	if q := spread[1] / spread[1000]; q < 27 || q > 36 {
		t.Errorf("the spread from one molecule is %g times that from a thousand, want about 31.6", q)
	}
}

// All ways through the first two cycles from one molecule, with p = 1/2: the
// tube holds 1, 2, 3 or 4 molecules with the chances 4/16, 6/16, 4/16 and
// 2/16. In 40,000 tubes each share may be off by 4 standard errors, 0.01.
func TestTwoCyclesByHand(t *testing.T) {
	rng := newRNG()
	count := map[int64]float64{}
	for _, c := range many(rng, 1, 0.5, 2, 40000) {
		count[c[2]] += 1.0 / 40000
	}
	for n, want := range map[int64]float64{1: 4. / 16, 2: 6. / 16, 3: 4. / 16, 4: 2. / 16} {
		if math.Abs(count[n]-want) > 0.01 {
			t.Errorf("%d molecules in a share %g of the tubes, want %g", n, count[n], want)
		}
	}
}

// Above 10,000 molecules the program draws the number of copies from the normal
// distribution. The mean and the spread of 4,000 draws agree with n p and with
// the root of n p (1 - p), as for one molecule at a time.
func TestManyMoleculesAtOnce(t *testing.T) {
	rng := newRNG()
	for _, n := range []int64{oneByOne - 1, oneByOne} {
		xs := make([]float64, 4000)
		for i := range xs {
			xs[i] = float64(copied(rng, n, 0.9))
		}
		mean, sd := meanAndSpread(xs)
		want := math.Sqrt(float64(n) * 0.09)
		if math.Abs(mean-0.9*float64(n)) > 4*want/math.Sqrt(4000) || math.Abs(sd/want-1) > 0.05 {
			t.Errorf("%d molecules: mean %g and spread %g of the copies, want %g and %g", n, mean, sd, 0.9*float64(n), want)
		}
	}
}

// With p = 1 a tenfold dilution costs 1/log10(2) = 3.32 cycles, and a line
// crosses at log2(threshold/start) exactly. With p = 0.9 two lines with many
// molecules are 1/log10(1.9) = 3.59 cycles apart.
func TestDilution(t *testing.T) {
	rng := newRNG()
	if math.Abs(tenfold(1)-3.3219) > 1e-4 {
		t.Errorf("a tenfold dilution costs %g cycles", tenfold(1))
	}
	for i, l := range series(rng, 1, 1e10, 2) {
		if want := math.Log2(1e4) + 3.321928*float64(i); math.Abs(l.Cycle-want) > 1e-3 || l.Spread != 0 {
			t.Errorf("start %d: cycle %g with a spread of %g, want %g", l.Start, l.Cycle, l.Spread, want)
		}
	}
	lines := series(rng, 0.9, 1e10, 500)
	for i := 1; i < 4; i++ {
		if d := lines[i].Cycle - lines[i-1].Cycle; math.Abs(d-3.5873) > 0.01 {
			t.Errorf("from %d to %d molecules: %g cycles, want 3.587", lines[i-1].Start, lines[i].Start, d)
		}
	}
	if lines[6].Spread < 10*lines[3].Spread {
		t.Errorf("one molecule crosses with a spread of %g cycles, a thousand with %g", lines[6].Spread, lines[3].Spread)
	}
}

func TestOutput(t *testing.T) {
	var a, b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-tubes", "50", "-out", dir}, &a); err != nil {
		t.Fatal(err)
	}
	if err := run([]string{"-tubes", "50"}, &b); err != nil {
		t.Fatal(err)
	}
	if a.String() != b.String() {
		t.Error("two runs with one seed differ")
	}
	for name, lines := range map[string]int{"copies.csv": 95, "tubes.csv": 33, "dilution.csv": 9, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for x, want := range map[float64]string{1: "1", 999: "999", 1000: "1,000", 1234567: "1,234,567"} {
		if got := group(x); got != want {
			t.Errorf("group(%g) = %s, want %s", x, got, want)
		}
	}
	for _, args := range [][]string{{"-p", "0"}, {"-p", "1.1"}, {"-p", "NaN"}, {"-cycles", "41"}, {"-tubes", "1"}, {"-threshold", "10"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
