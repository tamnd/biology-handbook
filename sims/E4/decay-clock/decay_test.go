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

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 9)) }

// Equal numbers of parent and daughter give exactly one half-life, for crystals
// of each size and for any half-life. Three daughters for each parent give two
// half-lives, and seven give three.
func TestEqualNumbersGiveOneHalfLife(t *testing.T) {
	for _, half := range []float64{0.00573, 704, 1250, 4468, 1e6} {
		for _, atoms := range []int{8, 1000, 1000000} {
			c := clock{atoms: atoms, half: half}
			for lives, parent := range map[float64]int{0: atoms, 1: atoms / 2, 2: atoms / 4, 3: atoms / 8} {
				if got := c.measured(parent); math.Abs(got-lives*half) > 1e-12*half {
					t.Errorf("half-life %g, %d of %d parent atoms left: age %g, want %g", half, parent, atoms, got, lives*half)
				}
			}
		}
	}
}

// The formula inverts the law of decay: with P = P0 e^(-lambda t) and
// D = P0 - P it gives back t.
func TestFormulaInvertsDecay(t *testing.T) {
	c := clock{atoms: 1000, half: 4468}
	for age := 0.0; age <= 20000; age += 37 {
		p := math.Exp(-c.lambda() * age)
		if got := c.age((1 - p) / p); math.Abs(got-age) > 1e-8 {
			t.Fatalf("age %g comes back as %g", age, got)
		}
	}
}

// The parent atoms that are left after one-by-one decay follow the binomial
// distribution. The sum of the squared differences has a chi-squared
// distribution with 12 degrees of freedom.
func TestAtomsLeftAreBinomial(t *testing.T) {
	const crystals = 20000
	c := clock{atoms: 12, half: 100}
	rng := source(1)
	tally := [13]float64{}
	for range crystals {
		tally[c.left(rng, 100)]++
	}
	chi, all := 0.0, 0.0
	for p := range tally {
		want := crystals * c.chance(p, 100)
		all += c.chance(p, 100)
		chi += (tally[p] - want) * (tally[p] - want) / want
	}
	if math.Abs(all-1) > 1e-12 {
		t.Errorf("the chances add up to %g", all)
	}
	t.Logf("chi-squared %.2f with 12 degrees of freedom", chi)
	if chi > 39.1 { // passed by chance 1 time in 10,000
		t.Errorf("chi-squared is %g", chi)
	}
}

// Half of 1,000 atoms are gone after about one half-life. The mean moment of the
// decay number 500 is the sum of 1/(lambda n) for n from 501 to 1,000.
func TestMomentOfHalf(t *testing.T) {
	const runs = 4000
	c := clock{atoms: 1000, half: 4468}
	want, v := 0.0, 0.0
	for n := 501; n <= 1000; n++ {
		w := 1 / (c.lambda() * float64(n))
		want += w
		v += w * w
	}
	if math.Abs(want-c.half) > 0.001*c.half {
		t.Errorf("the exact mean %g is far from one half-life", want)
	}
	rng, got := source(2), 0.0
	for range runs {
		times := c.decays(rng)
		if before(times, times[499]) != 500 {
			t.Fatal("the count of the decays is wrong")
		}
		got += times[499] / runs
	}
	t.Logf("mean moment %.1f, exact %.1f", got, want)
	if math.Abs(got-want) > limit*math.Sqrt(v/runs) {
		t.Errorf("mean moment %g, want %g", got, want)
	}
}

// The mean and the spread of the ages of 5,000 small crystals agree with the
// exact sums, for three sizes, three ages and with a loss of daughter atoms.
func TestSpreadOfSmallCrystals(t *testing.T) {
	const crystals = 5000
	for i, c := range []clock{{20, 4468, 0}, {100, 4468, 0}, {1000, 4468, 0}, {100, 4468, 0.1}} {
		for j, age := range []float64{500, 3000, 6000} {
			rng := source(uint64(10 + 3*i + j))
			left := make([]int, crystals)
			for k := range left {
				left[k] = c.left(rng, age)
			}
			mean, sd, none := c.spread(left)
			wantMean, wantSD := c.exact(age)
			// The standard error of the spread, from the fourth power of the
			// differences in the same crystals.
			fourth, n := 0.0, float64(crystals-none)
			for _, p := range left {
				if p > 0 {
					fourth += math.Pow(c.measured(p)-mean, 4) / n
				}
			}
			se := math.Sqrt((fourth-math.Pow(sd, 4))/n) / (2 * sd)
			t.Logf("%d atoms, age %g, loss %g: mean %.0f (exact %.0f), spread %.1f (exact %.1f, short formula %.1f)", c.atoms, age, c.lost, mean, wantMean, sd, wantSD, c.short(age))
			if math.Abs(mean-wantMean) > limit*wantSD/math.Sqrt(n) {
				t.Errorf("%d atoms, age %g: mean %g, want %g", c.atoms, age, mean, wantMean)
			}
			if math.Abs(sd-wantSD) > limit*se {
				t.Errorf("%d atoms, age %g: spread %g, want %g with standard error %g", c.atoms, age, sd, wantSD, se)
			}
		}
	}
}

// For a large crystal the exact spread comes close to the short formula
// sqrt((e^(lambda t) - 1)/atoms)/lambda, so 100 times the atoms give one tenth of
// the spread.
func TestShortFormula(t *testing.T) {
	big, small := clock{100000, 4468, 0}, clock{1000, 4468, 0}
	for _, age := range []float64{300, 3000, 9000} {
		want := math.Sqrt((math.Exp(big.lambda()*age)-1)/100000) / big.lambda()
		if got := big.short(age); math.Abs(got/want-1) > 1e-9 {
			t.Errorf("age %g: short formula %g, want %g", age, got, want)
		}
		_, a := big.exact(age)
		_, b := small.exact(age)
		if math.Abs(a/want-1) > 0.001 || math.Abs(b/a/10-1) > 0.01 {
			t.Errorf("age %g: exact spread %g and %g, short formula %g", age, a, b, want)
		}
	}
	lossy := clock{100000, 4468, 0.2}
	if _, sd := lossy.exact(3000); math.Abs(sd/lossy.short(3000)-1) > 0.001 {
		t.Errorf("with loss: exact spread %g, short formula %g", sd, lossy.short(3000))
	}
}

// A crystal that has lost daughter atoms always seems too young.
func TestLossMakesYoung(t *testing.T) {
	whole, lossy := clock{1000, 4468, 0}, clock{1000, 4468, 0.1}
	for p := 1; p < 1000; p++ {
		if lossy.measured(p) >= whole.measured(p) {
			t.Fatalf("%d parent atoms left: %g with loss, %g with none", p, lossy.measured(p), whole.measured(p))
		}
	}
	if got, want := lossy.measured(500), 4468*math.Log2(1.9); math.Abs(got-want) > 1e-9 {
		t.Errorf("half gone and a tenth lost: age %g, want %g", got, want)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-atoms", "100", "-crystals", "200", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"one.csv": 43, "ages.csv": 0, "sizes.csv": 6, "summary.json": 0} {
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
	if err := run([]string{"-atoms", "2", "-age", "20000", "-crystals", "50"}, &b); err != nil {
		t.Errorf("a crystal with two atoms: %v", err)
	}
	if text := b.String(); strings.Contains(text, "NaN") || strings.Contains(text, "Inf") {
		t.Error("the text has a number that is no number")
	}
	for _, args := range [][]string{{"-atoms", "3"}, {"-atoms", "0"}, {"-half", "0"}, {"-age", "NaN"}, {"-age", "1e9"}, {"-crystals", "1"}, {"-lost", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
