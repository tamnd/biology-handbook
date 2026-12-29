package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"testing"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// At rest the mean and the variance are both k/g. The test takes 8,000 cells
// for each of three means, after 9 mean lives of a molecule, when 1 part in
// 8,000 of the way to rest is left. For a Poisson distribution with the mean
// m the standard error of the mean is sqrt(m/cells) and that of the variance is
// sqrt((m + 2 m m)/cells).
func TestMeanAndVarianceAtRest(t *testing.T) {
	const cells = 8000
	for i, c := range []struct{ k, g float64 }{{0.05, 0.1}, {1, 0.1}, {40, 2}} {
		m := c.k / c.g
		numbers := cellsInTime(source(uint64(i)), c.k, c.g, 0, cells, []float64{9 / c.g})
		mean, variance := moments(numbers[0])
		seMean, seVariance := math.Sqrt(m/cells), math.Sqrt((m+2*m*m)/cells)
		t.Logf("k/g = %g: mean %.4f (%.1f standard errors), variance %.4f (%.1f)", m, mean, (mean-m)/seMean, variance, (variance-m)/seVariance)
		if math.Abs(mean-m) > limit*seMean || math.Abs(variance-m) > limit*seVariance {
			t.Errorf("k/g = %g: mean %g and variance %g", m, mean, variance)
		}
	}
}

// Over 100 seeds with 200 cells each, the errors of the mean and of the
// variance, counted in standard errors, have the mean 0. The limit is 4 divided
// by the root of 100.
func TestManySeeds(t *testing.T) {
	const seeds, cells, m = 100, 200, 10.0
	var a, b float64
	for seed := range uint64(seeds) {
		mean, variance := moments(cellsInTime(source(100+seed), 1, 0.1, 0, cells, []float64{120})[0])
		a += (mean - m) / math.Sqrt(m/cells) / seeds
		b += (variance - m) / math.Sqrt((m+2*m*m)/cells) / seeds
	}
	t.Logf("the mean errors are %.3f and %.3f standard errors", a, b)
	if math.Abs(a) > limit/math.Sqrt(seeds) || math.Abs(b) > limit/math.Sqrt(seeds) {
		t.Errorf("the errors of the mean and of the variance have the means %g and %g", a, b)
	}
}

// On the way to rest the numbers follow the exact mean and variance, also from
// a start of 30 molecules. The fourth moment of this distribution is close to
// that of a normal one, so the standard error of the variance is about
// v sqrt(2/cells + 1/(v cells)).
func TestOnTheWay(t *testing.T) {
	const cells, k, g, start = 20000, 1.0, 0.1, 30
	times := []float64{2, 7, 20}
	for i, numbers := range cellsInTime(source(5), k, g, start, cells, times) {
		m, v := theory(k, g, start, times[i])
		mean, variance := moments(numbers)
		if math.Abs(mean-m) > limit*math.Sqrt(v/cells) || math.Abs(variance-v) > limit*v*math.Sqrt((2+1/v)/cells) {
			t.Errorf("after %g minutes: mean %g and variance %g, want %g and %g", times[i], mean, variance, m, v)
		}
	}
}

// Worked by hand: with the mean 2 the chance of 0 molecules is exp(-2) =
// 0.1353, and 3 molecules have the chance 8/6 exp(-2) = 0.1804. The chances add
// up to 1.
func TestPoisson(t *testing.T) {
	if a, b := poisson(0, 2), poisson(3, 2); math.Abs(a-0.135335) > 1e-6 || math.Abs(b-0.180447) > 1e-6 {
		t.Errorf("the chances are %g and %g", a, b)
	}
	sum := 0.0
	for n := range 2000 {
		sum += poisson(n, 1000)
	}
	if math.Abs(sum-1) > 1e-9 {
		t.Errorf("the chances add up to %g", sum)
	}
}

// In the list of events each molecule number follows from the one before, and
// the waiting times add up to the time.
func TestEvents(t *testing.T) {
	rows := oneCell(source(3), 1, 0.1, 0, 1000)[1:]
	if len(rows) != listEvents {
		t.Fatalf("%d events, want %d", len(rows), listEvents)
	}
	n, at := 0, 0.0
	for _, r := range rows {
		before, _ := strconv.Atoi(r[4])
		after, _ := strconv.Atoi(r[5])
		waited, _ := strconv.ParseFloat(r[2], 64)
		now, _ := strconv.ParseFloat(r[1], 64)
		if before != n || (r[3] == "made") != (after == n+1) || (r[3] == "lost") != (after == n-1) {
			t.Errorf("event %s: %s from %d to %d after %d", r[0], r[3], before, after, n)
		}
		if at += waited; math.Abs(at-now) > 1e-3 {
			t.Errorf("event %s: the waiting times add up to %g, and the time is %g", r[0], at, now)
		}
		n = after
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-cells", "500", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"events.csv": 22, "paths.csv": 103, "moments.csv": 103, "counts.csv": 0, "summary.json": 0} {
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
	for _, args := range [][]string{{"-k", "0"}, {"-g", "-1"}, {"-minutes", "NaN"}, {"-cells", "1"}, {"-start", "-1"}, {"-k", "1e6"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
