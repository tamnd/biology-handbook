package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"sort"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run. The
// limit is 4 standard errors: with a new seed, a correct program fails one
// comparison with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

func grow(rng *rand.Rand, cultures, doublings int, m float64) []int64 {
	mu := m / divisions(doublings)
	return sample(rng, cultures, func(rng *rand.Rand) int64 { return growth(rng, doublings, mu) })
}

// The share of the cultures with no resistant cell is e^(-m). The test makes
// 20,000 cultures of 2^27 cells for each m. The standard error of a share p is
// sqrt(p(1-p)/20000), at most 0.0035, so the result may be off by at most 0.014.
// The exact share is (1 - m/D)^D for D divisions, and for this D it differs from
// e^(-m) by less than 1e-7.
func TestShareWithNoMutant(t *testing.T) {
	const cultures, doublings = 20000, 27
	for i, m := range []float64{0.3, 1, 2.5} {
		want := math.Exp(-m)
		d := divisions(doublings)
		if exact := math.Exp(d * math.Log1p(-m/d)); math.Abs(exact-want) > 1e-7 {
			t.Errorf("m = %g: (1 - m/D)^D is %g and e^-m is %g", m, exact, want)
		}
		got := describe(grow(source(uint64(i)), cultures, doublings, m)).none
		se := math.Sqrt(want * (1 - want) / cultures)
		t.Logf("growth, m = %g: none in %.4f of %d cultures, want %.4f, limit %.4f", m, got, cultures, want, limit*se)
		if math.Abs(got-want) > limit*se {
			t.Errorf("m = %g: no mutant in %g of the cultures, want %g with standard error %g", m, got, want, se)
		}
	}
}

// The same share in the contact model, when each of N cells becomes resistant
// with the chance m/N. The runs and the limit are those of the test above.
func TestShareWithNoMutantAfterContact(t *testing.T) {
	const cultures, cells, m = 20000, 1 << 27, 1.0
	xs := contact(source(10), cultures, cells, m)
	want := math.Exp(-m)
	se := math.Sqrt(want * (1 - want) / cultures)
	if got := describe(xs).none; math.Abs(got-want) > limit*se {
		t.Errorf("no mutant in %g of the cultures, want %g with standard error %g", got, want, se)
	}
}

// In the contact model the variance over the mean is 1 - p, which is 1 for a
// small chance p. For 20,000 cultures the standard error of the ratio is about
// sqrt(2/20000) = 0.01, so the result may be off by 0.04.
func TestContactVarianceIsTheMean(t *testing.T) {
	const cultures, cells = 20000, 1 << 27
	for i, mean := range []float64{1, 13.5, 100} {
		xs := contact(source(uint64(20+i)), cultures, cells, mean)
		s := describe(xs)
		t.Logf("contact, mean %g: variance over mean %.4f, want 1, limit 0.04", mean, s.variance/s.mean)
		if got := s.variance / s.mean; math.Abs(got-1) > limit*math.Sqrt(2.0/cultures) {
			t.Errorf("mean %g: variance over mean is %g, want 1", mean, got)
		}
		if se := math.Sqrt(mean / cultures); math.Abs(s.mean-mean) > limit*se {
			t.Errorf("the mean is %g, want %g with standard error %g", s.mean, mean, se)
		}
	}
}

// In the growth model the variance over the mean is far above 1. The test makes
// 200 experiments of 100 cultures. In one experiment with m = 1, a family of at
// least 2^k resistant cells turns up about 100/2^k times, so no fixed standard
// error exists: a few large families make the variance. The test asks for three
// things. The middle ratio of the 200 experiments is above 20. At most 10 of
// the 200 ratios are below 5. Each ratio is above the limit of chance for the
// contact model, 1 + 4 sqrt(2/99) = 1.57.
func TestGrowthVarianceIsFarAboveTheMean(t *testing.T) {
	const experiments, cultures = 200, 100
	rng := source(30)
	var ratios []float64
	for range experiments {
		s := describe(grow(rng, cultures, 27, 1))
		ratios = append(ratios, s.variance/s.mean)
	}
	sort.Float64s(ratios)
	t.Logf("growth: variance over mean in %d experiments of %d cultures: least %.1f, tenth from below %.1f, middle %.1f, largest %.0f",
		experiments, cultures, ratios[0], ratios[10], ratios[experiments/2], ratios[experiments-1])
	if ratios[experiments/2] < 20 {
		t.Errorf("the middle ratio is %g, want more than 20", ratios[experiments/2])
	}
	if ratios[10] < 5 {
		t.Errorf("more than 10 of the ratios are below 5")
	}
	if ratios[0] < 1+limit*math.Sqrt(2.0/99) {
		t.Errorf("the least ratio is %g, within the reach of the contact model", ratios[0])
	}
}

// A small culture of 64 cells has a mean and a variance that a test can reach.
// The test makes 200,000 cultures and compares both with the exact values. The
// standard errors come from the spread of the cultures: about 0.012 for the
// mean near 3.0 and 0.28 for the variance near 29.
func TestGrowthAgainstTheExactMeanAndVariance(t *testing.T) {
	const cultures, doublings, m = 200000, 6, 1.0
	mu := m / divisions(doublings)
	xs := grow(source(40), cultures, doublings, m)
	s := describe(xs)
	var fourth float64
	for _, x := range xs {
		d := float64(x) - s.mean
		fourth += d * d * d * d / cultures
	}
	mean, variance := growthMean(doublings, mu), growthVariance(doublings, mu)
	seMean, seVariance := math.Sqrt(variance/cultures), math.Sqrt((fourth-s.variance*s.variance)/cultures)
	t.Logf("64 cells: mean %.3f, want %.3f, error %.3f; variance %.2f, want %.2f, error %.2f",
		s.mean, mean, seMean, s.variance, variance, seVariance)
	if math.Abs(s.mean-mean) > limit*seMean {
		t.Errorf("the mean is %g, want %g with standard error %g", s.mean, mean, seMean)
	}
	if math.Abs(s.variance-variance) > limit*seVariance {
		t.Errorf("the variance is %g, want %g with standard error %g", s.variance, variance, seVariance)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	// The first call has a chance of mutation so small that no cell resists.
	if err := run([]string{"-m", "1e-9", "-cultures", "200", "-out", t.TempDir()}, &b); err != nil {
		t.Fatal(err)
	}
	if err := run([]string{"-cultures", "200", "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	data, err := os.ReadFile(filepath.Join(dir, "cultures.csv"))
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.Count(string(data), "\n"); got != 102 {
		t.Errorf("cultures.csv has %d lines, want 102", got)
	}
	for _, name := range []string{"distribution.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, name)); err != nil {
			t.Error(err)
		}
	}
}

func TestBadFlags(t *testing.T) {
	var b strings.Builder
	for _, args := range [][]string{{"-m", "0"}, {"-m", "NaN"}, {"-m", "9", "-doublings", "5"}, {"-doublings", "41"}, {"-cultures", "99"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
