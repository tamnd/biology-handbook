package main

import (
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run.
func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// 40 independent mice in each group are as precise as 16 pairs with r = 0.6.
// With r = 0 the pairs save nothing. All numbers are exact, because r is a
// fraction.
func TestMiceNeeded(t *testing.T) {
	for tenths, want := range map[int64]int{0: 40, 2: 32, 4: 24, 6: 16, 8: 8} {
		r := big.NewRat(tenths, 10)
		if got := partnersNeeded(40, r); got != want {
			t.Errorf("r = 0.%d: %d mice, want %d", tenths, got, want)
		}
		if a, b := varianceIndependent(40), variancePartners(want, toFloat(r)); math.Abs(a-b) > 1e-15 {
			t.Errorf("r = 0.%d: the variances are %g and %g", tenths, a, b)
		}
		if got := independentAlike(want, r); got != 40 {
			t.Errorf("r = 0.%d: %d pairs are like %d independent mice, want 40", tenths, want, got)
		}
	}
	if got := partnersNeeded(41, big.NewRat(6, 10)); got != 17 {
		t.Errorf("41 mice become %d, want 16.4 rounded up to 17", got)
	}
}

// The values of 200,000 pairs have variance 1 and correlation r. The standard
// error of the mean product of a pair is sqrt((1 + r^2)/pairs), and the one of
// a variance is sqrt(2/pairs). Each may be off by 4 of them.
func TestLitterMates(t *testing.T) {
	const pairs = 200000
	rng := source(1)
	for _, r := range []float64{0, 0.2, 0.6, 0.8, 0.95} {
		xx, yy, xy := 0.0, 0.0, 0.0
		for range pairs {
			x, y := pair(rng, r)
			xx, yy, xy = xx+x*x/pairs, yy+y*y/pairs, xy+x*y/pairs
		}
		if limit := 4 * math.Sqrt(2.0/pairs); math.Abs(xx-1) > limit || math.Abs(yy-1) > limit {
			t.Errorf("r = %g: the variances are %.4f and %.4f, want 1 within %.4f", r, xx, yy, limit)
		}
		if limit := 4 * math.Sqrt((1+r*r)/pairs); math.Abs(xy-r) > limit {
			t.Errorf("r = %g: the correlation is %.4f, off by more than %.4f", r, xy, limit)
		}
	}
}

// The variance of the difference of the means over 50,000 studies agrees with
// 2/n and 2(1 - r)/n. The standard error of a variance is sqrt(2/50000) of it,
// 0.63 percent, and it may be off by 4 of them, 2.5 percent. With new seeds, a
// correct program would fail one of the 18 comparisons about once in 900 times.
func TestVarianceOfTheDifference(t *testing.T) {
	const studies = 50000
	rng, limit := source(2), 4*math.Sqrt(2.0/studies)
	largest := 0.0
	check := func(what string, n int, r, drawn, formula float64) {
		off := math.Abs(drawn/formula - 1)
		largest = max(largest, off)
		if off > limit {
			t.Errorf("%s, n = %d, r = %g: %.5f, want %.5f", what, n, r, drawn, formula)
		}
	}
	for _, n := range []int{2, 5, 16} {
		check("independent", n, 0, spread(studies, func() float64 { return drawIndependent(rng, n, 1) }), 2/float64(n))
		for _, r := range []float64{0, 0.2, 0.4, 0.6, 0.8} {
			check("partners", n, r, spread(studies, func() float64 { return drawPartners(rng, n, r, 1) }), 2*(1-r)/float64(n))
		}
	}
	t.Logf("the largest distance is %.2f percent, the limit is %.2f", 100*largest, 100*limit)
}

// The limits of Student's t in printed tables, for 5 in 100 on both sides. For
// 1 and 2 degrees of freedom they are exact: tan(0.475 pi) and
// 0.95 sqrt(2/(1 - 0.95^2)).
func TestLimitsOfStudent(t *testing.T) {
	for df, want := range map[int]float64{4: 2.776, 6: 2.447, 10: 2.228, 22: 2.074, 30: 2.042, 60: 2.000} {
		if got := tLimit(df); math.Abs(got-want) > 0.0006 {
			t.Errorf("%d degrees of freedom: %.4f, want %.3f", df, got, want)
		}
	}
	for df, want := range map[int]float64{1: math.Tan(0.475 * math.Pi), 2: 0.95 * math.Sqrt(2/(1-0.95*0.95))} {
		if got := tLimit(df); math.Abs(got-want) > 1e-6 {
			t.Errorf("%d degrees of freedom: %.7f, want %.7f", df, got, want)
		}
	}
}

// finds plays one study and makes the t test on it.
func finds(rng *rand.Rand, n int, r, effect, limit float64, partners bool) bool {
	x, y := make([]float64, n), make([]float64, n)
	for i := range n {
		if partners {
			x[i], y[i] = pair(rng, r)
		} else {
			x[i], y[i] = rng.NormFloat64(), rng.NormFloat64()
		}
		x[i] += effect
	}
	if partners {
		d := make([]float64, n)
		for i := range d {
			d[i] = x[i] - y[i]
		}
		mean, v := meanAndVariance(d)
		return math.Abs(mean)/math.Sqrt(v/float64(n)) > limit
	}
	a, va := meanAndVariance(x)
	b, vb := meanAndVariance(y)
	return math.Abs(a-b)/math.Sqrt((va+vb)/float64(n)) > limit
}

func meanAndVariance(x []float64) (mean, v float64) {
	for _, a := range x {
		mean += a / float64(len(x))
	}
	for _, a := range x {
		v += (a - mean) * (a - mean) / float64(len(x)-1)
	}
	return mean, v
}

// The chance to find the effect, against 40,000 studies that are played and
// tested for each case. With no effect the test finds one 5 times in 100. Each
// share may be off by 4 standard errors. The textbook number is that 17
// independent mice in each group are the first to find an effect of one
// standard deviation with a chance of 80 in 100.
func TestChanceToFindTheEffect(t *testing.T) {
	const studies = 40000
	rng := source(3)
	for _, partners := range []bool{false, true} {
		for _, n := range []int{4, 5, 8, 16} {
			for _, effect := range []float64{0, 1} {
				df, want := 2*n-2, chanceIndependent(n, effect)
				if partners {
					df, want = n-1, chancePartners(n, 0.6, effect)
				}
				limit, found := tLimit(df), 0
				for range studies {
					if finds(rng, n, 0.6, effect, limit, partners) {
						found++
					}
				}
				if off := math.Abs(float64(found)/studies-want) / math.Sqrt(want*(1-want)/studies); off > 4 {
					t.Errorf("partners %t, n = %d, effect %g: found in %d of %d, want the share %.4f", partners, n, effect, found, studies, want)
				}
				if effect == 0 && math.Abs(want-0.05) > 1e-6 {
					t.Errorf("with no effect the chance is %g, want 0.05", want)
				}
			}
		}
	}
	if a, b := chanceIndependent(16, 1), chanceIndependent(17, 1); a >= 0.8 || b < 0.8 {
		t.Errorf("16 and 17 mice find the effect with chance %.3f and %.3f, want 0.8 between them", a, b)
	}
}

// Pairs are never as good as the formula for the variance says, because they
// have fewer degrees of freedom. With r = 0 they are a little worse than
// independent mice of the same number, and more pairs help. Where 5 pairs are
// enough by the formula, for 12 independent mice, the test needs 7.
func TestPriceOfFewPairs(t *testing.T) {
	for _, n := range []int{2, 3, 4, 5, 10, 20, 40} {
		if a, b := chancePartners(n, 0, 1), chanceIndependent(n, 1); a >= b {
			t.Errorf("%d pairs with r = 0: chance %.4f, not below %.4f", n, a, b)
		}
		if a, b := chancePartners(n, 0.6, 1), chancePartners(n+1, 0.6, 1); a >= b {
			t.Errorf("%d pairs are not worse than %d", n, n+1)
		}
	}
	// 2 pairs with r = 0.6 are as precise as 5 independent mice, 4 pairs as 10,
	// and so on, with no rounding.
	for _, n := range []int{2, 4, 6, 10, 20, 40} {
		if a, b := chancePartners(n, 0.6, 1), chanceIndependent(n*5/2, 1); a >= b {
			t.Errorf("%d pairs find the effect with chance %.4f, not below %.4f", n, a, b)
		}
	}
	if got := pairsFor(chanceIndependent(12, 1), 0.6, 1); got != 7 {
		t.Errorf("%d pairs do as well as 12 independent mice, want 7", got)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-studies", "1000", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"variance.csv": 8, "chance.csv": 6, "result.txt": 0, "summary.json": 0} {
		first, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		second, _ := os.ReadFile(filepath.Join(dirs[1], name))
		if string(first) != string(second) {
			t.Errorf("%s: two runs with one seed differ", name)
		}
		if got := strings.Count(string(first), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-mice", "1"}, {"-r", "1"}, {"-r", "-0.1"}, {"-r", "x"}, {"-r", ""}, {"-effect", "0"}, {"-effect", "NaN"}, {"-studies", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
