package main

import (
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

var ponds = []pond{{1.5, 0.5, 100, 5}, {1.5, 0.5, 100, 180}, {0.3, 0, 40, 1}, {4, 1, 500, 250}}

// The closed solution starts at the start, has the slope r N (1 - N/K) at each
// time, agrees with the rule of Runge and Kutta, and tends to K from below and
// from above.
func TestClosedSolution(t *testing.T) {
	for _, p := range ponds {
		if math.Abs(p.at(0)-float64(p.start)) > 1e-9 || math.Abs(p.at(40/p.r())-float64(p.k)) > 1e-9*float64(p.k) {
			t.Errorf("%v: from %g to %g", p, p.at(0), p.at(40/p.r()))
		}
		run := ode.Solve(func(_ float64, y []float64) []float64 { return []float64{p.rate(y[0])} }, 0, []float64{float64(p.start)}, 10/p.r(), 1000)
		for _, q := range run {
			h := 1e-4 / p.r()
			slope := (p.at(q.T+h) - p.at(q.T-h)) / (2 * h)
			if math.Abs(slope-p.rate(p.at(q.T))) > 1e-6*float64(p.k)*p.r() || math.Abs(q.Y[0]-p.at(q.T)) > 1e-8*float64(p.k) {
				t.Fatalf("%v at %g: slope %g and rate %g; Runge and Kutta %g and closed solution %g", p, q.T, slope, p.rate(p.at(q.T)), q.Y[0], p.at(q.T))
			}
		}
	}
}

// The growth is never above r K/4, and it is r K/4 at N = K/2 only. In fractions
// with no rounding, r K/4 - r N (1 - N/K) = (r/K) (N - K/2)^2 for each N from 0
// to 2 K in steps of a quarter.
func TestFastestAtHalf(t *testing.T) {
	for _, c := range []struct{ r, k int64 }{{1, 100}, {3, 7}, {2, 50}} {
		r, k := big.NewRat(c.r, 3), big.NewRat(c.k, 1)
		most := new(big.Rat).Mul(r, new(big.Rat).Quo(k, big.NewRat(4, 1)))
		for i := range 8*c.k + 1 {
			n := big.NewRat(i, 4)
			rate := new(big.Rat).Sub(big.NewRat(1, 1), new(big.Rat).Quo(n, k))
			rate.Mul(rate, n).Mul(rate, r)
			gap := new(big.Rat).Sub(most, rate)
			way := new(big.Rat).Sub(n, new(big.Rat).Quo(k, big.NewRat(2, 1)))
			square := new(big.Rat).Mul(way, way)
			square.Mul(square, new(big.Rat).Quo(r, k))
			if gap.Cmp(square) != 0 || (gap.Sign() == 0) != (2*i == 4*c.k) {
				t.Fatalf("r = %v, K = %v, N = %v: gap %v, square %v", r, k, n, gap, square)
			}
		}
	}
	for _, p := range ponds {
		half := float64(p.k) / 2
		if math.Abs(p.rate(half)-p.r()*float64(p.k)/4) > 1e-12*p.rate(half) {
			t.Errorf("%v: the rate at K/2 is %g", p, p.rate(half))
		}
	}
	// The closed solution passes K/2 at the time ln((K - N0)/N0)/r.
	if p := ponds[0]; math.Abs(p.half()-2.944439) > 1e-6 || math.Abs(p.at(p.half())-50) > 1e-9 {
		t.Errorf("half of the limit after %g years, with %g snails", p.half(), p.at(p.half()))
	}
}

// Births less deaths of a whole pond are the logistic equation.
func TestBirthsLessDeaths(t *testing.T) {
	for _, p := range ponds {
		for n := range 3 * p.k {
			x := float64(n)
			if math.Abs(p.births(x)-p.deaths(x)-p.rate(x)) > 1e-9*float64(p.k) {
				t.Fatalf("%v with %d snails: %g and %g", p, n, p.births(x)-p.deaths(x), p.rate(x))
			}
		}
	}
}

// The growth that the program measures in 2,000 ponds agrees with the equation in
// each class with at least 100 events. The events of a class differ from their
// expected number by a sum of steps with the mean 0, and the square of this sum
// is the number of events on average. In a class the snails go through some
// different numbers, and the mean of N^2 is above the square of the mean, by at
// most a quarter of the width of a class squared. The class with the fastest
// growth is that of K/2.
func TestMeasuredGrowth(t *testing.T) {
	p := ponds[0]
	_, seen := p.watch(source(2), 2000, []float64{0, 10})
	best := 0
	for i, c := range seen {
		events := float64(c.births + c.deaths)
		if events < 100 {
			continue
		}
		se := math.Sqrt(events) / c.years
		t.Logf("%.1f snails: growth %.3f, equation %.3f (standard error %.3f)", c.number(), c.growth(), p.rate(c.number()), se)
		if math.Abs(c.growth()-p.rate(c.number())) > limit*se+p.r()/float64(p.k)*25 {
			t.Errorf("%.1f snails: growth %g, want %g", c.number(), c.growth(), p.rate(c.number()))
		}
		if c.growth() > seen[best].growth() {
			best = i
		}
	}
	if best != 5 {
		t.Errorf("the growth is fastest in class %d, want 5", best)
	}
}

// Small ponds with K = 10 often lose all their snails. The share of empty ponds,
// the mean and the variance agree with the master equation.
func TestSmallPonds(t *testing.T) {
	const count = 10000
	p := pond{1.5, 0.5, 10, 3}
	times := []float64{0, 1, 5, 20}
	numbers, _ := p.watch(source(3), count, times)
	for i, year := range times[1:] {
		chances := p.chances(year)
		sum := 0.0
		for _, c := range chances {
			sum += c
		}
		if math.Abs(sum-1) > 1e-9 {
			t.Errorf("after %g years the chances add up to %g", year, sum)
		}
		m, v := spread(chances)
		mean, _ := moments(numbers[i+1])
		empty := 0.0
		for _, n := range numbers[i+1] {
			if n == 0 {
				empty += 1.0 / count
			}
		}
		t.Logf("after %g years: empty %.4f (exact %.4f), mean %.3f (exact %.3f)", year, empty, chances[0], mean, m)
		if math.Abs(empty-chances[0]) > limit*math.Sqrt(chances[0]*(1-chances[0])/count) || math.Abs(mean-m) > limit*math.Sqrt(v/count) {
			t.Errorf("after %g years: empty %g and mean %g, want %g and %g", year, empty, mean, chances[0], m)
		}
	}
}

// With no deaths but those of crowding, and a limit far away, the numbers are
// close to a pure birth process from 1 snail. The chance of 1 snail after a year
// is then exp(-1), and that of 2 is exp(-1) (1 - exp(-1)).
func TestPureBirth(t *testing.T) {
	c := pond{1, 0, 400, 1}.chances(1)
	if math.Abs(c[1]-math.Exp(-1)) > 2e-3 || math.Abs(c[2]-math.Exp(-1)*(1-math.Exp(-1))) > 2e-3 {
		t.Errorf("the chances of 1 and 2 snails are %g and %g", c[1], c[2])
	}
}

// In large ponds chance counts for little: the mean of 40 ponds with K = 10,000
// stays within 1 percent of K of the closed solution, and each pond within 6.
func TestLargePonds(t *testing.T) {
	p := pond{1.5, 0.5, 10000, 1000}
	times := []float64{0, 1, 2, 4, 8}
	numbers, _ := p.watch(source(4), 40, times)
	for i, year := range times {
		mean, _ := moments(numbers[i])
		if math.Abs(mean-p.at(year)) > 100 {
			t.Errorf("after %g years: mean %g, want %g", year, mean, p.at(year))
		}
		for _, n := range numbers[i] {
			if math.Abs(float64(n)-p.at(year)) > 600 {
				t.Errorf("after %g years: a pond has %d snails, want about %g", year, n, p.at(year))
			}
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-ponds", "50", "-k", "20", "-years", "5", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"curve.csv": 103, "ponds.csv": 103, "growth.csv": 0, "ends.csv": 0, "summary.json": 0} {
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
	// With K = 10 the class of an empty pond holds no pond years.
	b.Reset()
	if err := run([]string{"-k", "10", "-years", "5"}, &b); err != nil || strings.Contains(b.String(), "NaN") {
		t.Errorf("%v: %s", err, b.String())
	}
	for _, args := range [][]string{{"-birth", "0.5"}, {"-death", "NaN"}, {"-k", "1"}, {"-start", "0"}, {"-ponds", "3"}, {"-years", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
