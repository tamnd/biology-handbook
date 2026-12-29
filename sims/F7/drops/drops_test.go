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

// wellSpread is the known standard deviation of the computed mean when each run
// has the same number of molecules: the root of (e^m - 1 - m)/w. When the sample
// is taken by chance, it is the root of (e^m - 1)/w. Both hold for many wells.
func wellSpread(m float64, wells int) float64 {
	return math.Sqrt((math.Exp(m) - 1 - m) / float64(wells))
}

func sampleSpread(m float64, wells int) float64 {
	return math.Sqrt((math.Exp(m) - 1) / float64(wells))
}

// The share of empty wells is e^(-m). The mean of 300 runs with 20,000 wells may
// be off by 4 standard errors, which is e^(-m) times the spread of the computed
// mean, divided by the root of 300. At m = 0.69 half of the wells are empty. The
// reader gets the mean back within 4 standard errors, plus half of the squared
// spread, because the logarithm is not a straight line.
func TestEmptyShare(t *testing.T) {
	rng := newRNG()
	const wells, runs = 20000, 300
	for _, m := range []float64{0.1, 0.69, 1, 2, 5} {
		r := measure(rng, wells, m, runs)
		sd := wellSpread(m, wells)
		limit := 4 * sd / math.Sqrt(runs)
		t.Logf("m %g: empty %.5f, e^-m %.5f, computed back %.5f, spread %.5f (theory %.5f), with a sample %.5f (theory %.5f)",
			m, r.Empty, r.Limit, r.Back, r.Spread, sd, r.Sampled, sampleSpread(m, wells))
		if math.Abs(r.Empty/math.Exp(-m)-1) > limit+1e-4 {
			t.Errorf("m %g: a share %g is empty, want %g", m, r.Empty, math.Exp(-m))
		}
		if math.Abs(r.Back-m) > limit+sd*sd/2+1e-4 {
			t.Errorf("m %g: the reader finds %g", m, r.Back)
		}
		// The spread of 300 runs is known to about 4 percent.
		if math.Abs(r.Spread/sd-1) > 0.17 || math.Abs(r.Sampled/sampleSpread(m, wells)-1) > 0.17 {
			t.Errorf("m %g: spreads %g and %g, want %g and %g", m, r.Spread, r.Sampled, sd, sampleSpread(m, wells))
		}
	}
	if half := measure(rng, wells, 0.69, runs).Empty; math.Abs(half-0.5) > 0.003 {
		t.Errorf("at m = 0.69 a share %g is empty, want one half", half)
	}
}

// With few wells the exact share is (1 - 1/w)^N and not e^(-m). For 10 wells and
// 10 molecules it is 0.9^10 = 0.3487, and e^(-1) is 0.3679. In 100,000 runs
// the mean share has a standard error of 0.0003, and it may be off by 0.0015.
func TestTenWells(t *testing.T) {
	rng := newRNG()
	sum := 0.0
	for range 100000 {
		sum += emptyShare(fill(rng, 10, 10)) / 100000
	}
	if math.Abs(sum-0.3487) > 0.0015 {
		t.Errorf("a share %g of ten wells is empty, want 0.3487", sum)
	}
	if got := measure(rng, 10, 1, 2).Exact; math.Abs(got-0.34868) > 1e-5 {
		t.Errorf("the exact share is %g, want 0.34868", got)
	}
}

// (1 - 1/w)^N comes closer and closer to e^(-m) with more wells: ten times as
// many wells make the difference ten times as small.
func TestLimit(t *testing.T) {
	before := 0.0
	for _, wells := range []int{100, 1000, 10000, 100000} {
		off := math.Exp(-1) - math.Pow(1-1/float64(wells), float64(wells))
		if before > 0 && math.Abs(before/off-10) > 0.1 {
			t.Errorf("%d wells: the difference falls by a factor of %g, want 10", wells, before/off)
		}
		before = off
	}
}

// No molecule is lost, and the reader's formula turns e^(-m) back into m.
func TestSmallThings(t *testing.T) {
	total := 0
	for _, n := range fill(newRNG(), 12345, 100) {
		total += n
	}
	if total != 12345 {
		t.Errorf("the wells hold %d molecules, want 12345", total)
	}
	if got := meanFrom(0.5); math.Abs(got-0.6931) > 1e-4 {
		t.Errorf("half empty gives a mean of %g, want 0.6931", got)
	}
	if !math.IsInf(meanFrom(0), 1) {
		t.Error("no empty well must give no answer")
	}
}

// A sample taken by chance has the mean and the variance of Poisson: both are
// 50. In 20,000 samples the mean may be off by 4 standard errors, 0.2, and the
// variance by 4 percent.
func TestTaken(t *testing.T) {
	rng := newRNG()
	xs := make([]float64, 20000)
	for i := range xs {
		xs[i] = float64(taken(rng, 50))
	}
	mean, sd := meanAndSpread(xs)
	if math.Abs(mean-50) > 0.2 || math.Abs(sd*sd/50-1) > 0.04 {
		t.Errorf("the samples have the mean %g and the variance %g, want 50 and 50", mean, sd*sd)
	}
}

func TestOutput(t *testing.T) {
	var a, b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-runs", "5", "-out", dir}, &a); err != nil {
		t.Fatal(err)
	}
	if err := run([]string{"-runs", "5"}, &b); err != nil {
		t.Fatal(err)
	}
	if a.String() != b.String() {
		t.Error("two runs with one seed differ")
	}
	for _, name := range []string{"wells.csv", "counts.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(dir, name)); err != nil {
			t.Error(err)
		}
	}
	// With twenty molecules for each of 100 wells no well is empty. The program
	// must say so and must not write an infinite mean.
	b.Reset()
	if err := run([]string{"-wells", "100", "-means", "20", "-runs", "5", "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(b.String(), "5 of 5 runs had no empty well") {
		t.Errorf("no word on full wells:\n%s", b.String())
	}
	for _, args := range [][]string{{"-wells", "5"}, {"-means", "1,x"}, {"-means", "NaN"}, {"-means", "0"}, {"-runs", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
