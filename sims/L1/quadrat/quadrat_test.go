package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// around gives the mean of the list and the standard error of the mean.
func around(list []float64) (mean, se float64) {
	n := float64(len(list))
	for _, x := range list {
		mean += x / n
	}
	for _, x := range list {
		se += (x - mean) * (x - mean)
	}
	return mean, math.Sqrt(se / (n - 1) / n)
}

// The variance over the mean has the exact value for each kind of field and for
// five sizes of the square, over 200 fields with 200 squares each. For the
// random field that value is 1 less the share of the field under the square.
func TestRatio(t *testing.T) {
	p := plan{side: 20, cells: 40, family: 10, spread: 0.3}
	for i, size := range []float64{0.2, 0.5, 1, 1.3, 3} {
		for kind, name := range names {
			m := p.mean(kind, size)
			got, se := around(p.survey(source(uint64(10*i+kind)), kind, size, 200, 200))
			t.Logf("%s, side %g: variance/mean %.4f, exact %.4f (%.1f standard errors)", name, size, got/m, p.ratio(kind, size), (got/m-p.ratio(kind, size))/(se/m))
			if math.Abs(got/m-p.ratio(kind, size)) > limit*se/m {
				t.Errorf("%s, side %g: variance/mean %g, want %g", name, size, got/m, p.ratio(kind, size))
			}
		}
	}
}

// The exact ratios, worked by hand. A square of 1 m on the even field with cells
// of half a metre has t = 2 - 1/3 = 5/3, so the ratio is 1 - 25/36 = 11/36. A
// family that stands on one point is always counted whole, so the ratio is the
// size of the family. A family that is spread far out looks like plants at
// random.
func TestByHand(t *testing.T) {
	p := plan{side: 1000, cells: 2000, family: 10, spread: 0.3}
	for _, c := range []struct {
		name      string
		got, want float64
		within    float64
	}{
		{"random", p.ratio(0, 1), 1, 1e-5},
		{"even", p.ratio(2, 1), 11.0 / 36, 1e-12},
		{"family on one point", plan{1000, 2000, 10, 1e-6}.ratio(1, 1), 10, 1e-4},
		{"family spread far", plan{1000, 2000, 10, 40}.ratio(1, 1), 1, 1e-3},
		{"even, tiny square", p.ratio(2, 0.001), 1, 1e-5},
	} {
		if math.Abs(c.got-c.want) > c.within {
			t.Errorf("%s: %g, want %g", c.name, c.got, c.want)
		}
	}
	if m := p.mean(0, 1); m != 4 {
		t.Errorf("the mean is %g, want 4", m)
	}
}

// One square on each of 8,000 random fields: the counts follow the binomial
// distribution of n plants, each in the square with the chance s. The sum of
// the squared differences has a chi-squared distribution, here with 10 degrees
// of freedom. Its mean is 10 and its standard deviation is 4.5.
func TestCounts(t *testing.T) {
	const fields = 8000
	p := plan{side: 10, cells: 20, family: 1, spread: 1}
	rng := source(7)
	tally := make([]float64, 11)
	for range fields {
		n := p.plant(rng, 0).count(place{rng.Float64() * 10, rng.Float64() * 10}, 1)
		tally[min(n, 10)]++
	}
	s, left, chi := 1.0/100, 1.0, 0.0
	chance := math.Pow(1-s, float64(p.plants()))
	for n := range 11 {
		if n == 10 {
			chance = left
		}
		chi += (tally[n] - fields*chance) * (tally[n] - fields*chance) / (fields * chance)
		left -= chance
		chance *= float64(p.plants()-n) / float64(n+1) * s / (1 - s)
	}
	t.Logf("chi-squared %.2f with 10 degrees of freedom", chi)
	if chi > 35.6 { // passed by chance 1 time in 10,000
		t.Errorf("chi-squared is %g", chi)
	}
}

// A count is the same as a look at each plant, also for squares that pass the
// edge of the field, and squares that fill the field hold all its plants.
func TestCountAndEdge(t *testing.T) {
	p := plan{side: 20, cells: 30, family: 5, spread: 0.5}
	rng := source(8)
	for kind := range names {
		f := p.plant(rng, kind)
		for range 300 {
			at, size, want := place{rng.Float64() * 20, rng.Float64() * 20}, 0.1+4*rng.Float64(), 0
			for _, bin := range f.bins {
				for _, q := range bin {
					if math.Mod(q.x-at.x+20, 20) < size && math.Mod(q.y-at.y+20, 20) < size {
						want++
					}
				}
			}
			if got := f.count(at, size); got != want {
				t.Fatalf("%s: %d plants, want %d", names[kind], got, want)
			}
		}
		sum := 0
		for i := range 5 {
			for j := range 5 {
				sum += f.count(place{0.5 + 4*float64(i), 0.5 + 4*float64(j)}, 4)
			}
		}
		if sum != 900 {
			t.Errorf("%s: 25 squares hold %d plants, want 900", names[kind], sum)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-side", "20", "-squares", "100", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"plants.csv": 0, "throws.csv": 22, "counts.csv": 0, "sizes.csv": 8, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
		if again, _ := os.ReadFile(filepath.Join(dirs[1], name)); string(again) != string(data) {
			t.Errorf("%s: two runs with one seed differ", name)
		}
	}
	for _, args := range [][]string{{"-side", "5"}, {"-density", "NaN"}, {"-size", "0"}, {"-size", "30"}, {"-squares", "1"}, {"-family", "0"}, {"-spread", "9"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
