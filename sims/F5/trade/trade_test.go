package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/kinetics"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

var standard = experiment{start: 10, days: []float64{2, 4, 6, 8, 10}}

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// exact gives samples whose means and variances are the exact ones. Two
// colonies at mean - s and mean + s have the variance 2 s s.
func exact(b, d float64) []sample {
	var all []sample
	for _, day := range standard.days {
		m, v := kinetics.BirthsAndDeathsAt(day, standard.start, b, d)
		s := math.Sqrt(v / 2)
		all = append(all, newSample(day, []float64{m - s, m + s}))
	}
	return all
}

// The means fix only the difference. With exact means, each pair of rates with
// the true difference has the misfit 0, up to rounding, for deaths from 0 to 10
// each day. A difference that is wrong by 0.01 has a misfit above zero. The fit
// finds the difference within 1e-9.
func TestMeansFixOnlyTheDifference(t *testing.T) {
	all := exact(0.5, 0.3)
	for i := range 101 {
		d := float64(i) / 10
		if m := standard.misfitMeans(all, (d+0.2)-d); m > 1e-20 {
			t.Errorf("b = %g and d = %g have the misfit %g", d+0.2, d, m)
		}
	}
	if m := standard.misfitMeans(all, 0.21); m < 1e-3 {
		t.Errorf("a wrong difference has the misfit %g", m)
	}
	// The same means come from pairs that are far apart.
	for _, p := range [][2]float64{{0.2, 0}, {1.2, 1}, {5.2, 5}} {
		f, err := standard.fit(exact(p[0], p[1]))
		if err != nil {
			t.Fatal(err)
		}
		if math.Abs(f.difference-0.2) > 1e-9 {
			t.Errorf("%v: the difference is %g, want 0.2", p, f.difference)
		}
		// The variance fixes the sum.
		if math.Abs(f.sum/(p[0]+p[1])-1) > 1e-7 {
			t.Errorf("%v: the sum is %g", p, f.sum)
		}
	}
}

// Worked by hand: 10 cells, b = 0.5 and d = 0.3 for 10 days give E = e^2 =
// 7.389, so the mean is 73.89 and the variance 10 times 0.8/0.2 times 7.389
// times 6.389 = 1888.4. With b = 0.2 and no deaths, the variance is a quarter of
// this.
func TestByHand(t *testing.T) {
	m, v := kinetics.BirthsAndDeathsAt(10, 10, 0.5, 0.3)
	n, u := kinetics.BirthsAndDeathsAt(10, 10, 0.2, 0)
	if math.Abs(m-73.89) > 0.01 || math.Abs(v-1888.4) > 0.1 || math.Abs(n-m) > 1e-9 || math.Abs(v/u-4) > 1e-9 {
		t.Errorf("means %g and %g, variances %g and %g", m, n, v, u)
	}
}

// 60 experiments with 100 colonies on each day. The errors of the difference
// have the mean 0 and the size that the program states, and so have the errors
// of the sum. The limits are 4/sqrt(60) for the mean, and 4/sqrt(120) for the
// spread, in standard errors. The spread of the sum gets a little more, because
// its standard error comes from a fourth moment and is itself uncertain.
func TestManyExperiments(t *testing.T) {
	const runs = 60
	var a, aa, b, bb float64
	for seed := range uint64(runs) {
		f, err := standard.fit(standard.count(source(seed), 0.5, 0.3, 100))
		if err != nil {
			t.Fatal(err)
		}
		x, y := (f.difference-0.2)/f.errDifference, (f.sum-0.8)/f.errSum
		a, aa, b, bb = a+x/runs, aa+x*x/runs, b+y/runs, bb+y*y/runs
	}
	t.Logf("difference: mean error %.2f, spread %.2f; sum: %.2f and %.2f standard errors", a, math.Sqrt(aa), b, math.Sqrt(bb))
	if math.Abs(a) > limit/math.Sqrt(runs) || math.Abs(b) > limit/math.Sqrt(runs) {
		t.Errorf("the mean errors are %g and %g standard errors", a, b)
	}
	if math.Abs(math.Sqrt(aa)-1) > 0.37 || math.Abs(math.Sqrt(bb)-1) > 0.45 {
		t.Errorf("the errors have the spreads %g and %g, want 1", math.Sqrt(aa), math.Sqrt(bb))
	}
}

// Extinction by luck. A line that starts with one cell has died out at the time
// t with the chance q = d (E - 1)/(b E - d). A colony of two cells has died out
// with the chance q*q.
func TestDiedOut(t *testing.T) {
	const b, d, at, colonies = 0.5, 0.3, 10.0, 8000
	grow := math.Exp((b - d) * at)
	q := d * (grow - 1) / (b*grow - d)
	for _, start := range []int{1, 2} {
		want := math.Pow(q, float64(start))
		got := experiment{start, []float64{at}}.count(source(7), b, d, colonies)[0].diedOut()
		t.Logf("from %d cells: a share of %.4f has died out, want %.4f", start, got, want)
		if math.Abs(got-want) > limit*math.Sqrt(want*(1-want)/colonies) {
			t.Errorf("from %d cells: a share of %g has died out, want %g", start, got, want)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-colonies", "50", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"days.csv": 7, "pairs.csv": 17, "colonies.csv": 152, "valley.csv": 1683, "summary.json": 0} {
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
	for _, args := range [][]string{{"-b", "-1"}, {"-b", "0", "-d", "0"}, {"-d", "NaN"}, {"-start", "0"}, {"-colonies", "1"}, {"-days", "100"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
