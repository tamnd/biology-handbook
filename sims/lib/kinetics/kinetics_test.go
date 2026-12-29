package kinetics

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/ssa"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

func off(got, want float64) float64 { return math.Abs(got/want - 1) }

// The slope of the closed solution is the rate. The slope is taken over 2e-4
// units of time, and its error goes as the square of this, so 1e-6 of the
// largest rate r k/4 is enough. The start may be below or above the limit.
func TestLogisticSolvesItsEquation(t *testing.T) {
	const r, k, h = 0.5, 1000.0, 1e-4
	for _, n0 := range []float64{1e-3, 10, 500, 1000, 3000} {
		if got := LogisticAt(0, n0, r, k); off(got, n0) > 1e-12 {
			t.Errorf("from %g: the start is %g", n0, got)
		}
		for i := range 101 {
			at := float64(i) / 2
			slope := (LogisticAt(at+h, n0, r, k) - LogisticAt(at-h, n0, r, k)) / (2 * h)
			if want := Logistic(LogisticAt(at, n0, r, k), r, k); math.Abs(slope-want) > 1e-6*r*k/4 {
				t.Errorf("from %g at t = %g: the slope is %g, want %g", n0, at, slope, want)
			}
		}
	}
	if LogisticAt(7, 0, r, k) != 0 {
		t.Error("a population of zero does not stay at zero")
	}
	if got := LogisticAt(200, 10, r, k); off(got, k) > 1e-12 {
		t.Errorf("after a long time the population is %g, want %g", got, k)
	}
}

// By hand: Hill with top 1, half 2 and n = 2 is 9/13 at the dose 3. With n = 1
// it is the curve of Michaelis and Menten. The doses for 90 and for 10 percent,
// found by halving an interval and not from a formula, have the ratio
// 81^(1/n).
func TestHill(t *testing.T) {
	if got := Hill(3, 1, 2, 2); off(got, 9.0/13) > 1e-12 {
		t.Errorf("Hill at 3 is %g, want 9/13", got)
	}
	if Hill(0, 5, 2, 3) != 0 || MichaelisMenten(0, 5, 2) != 0 || MichaelisMenten(2, 5, 2) != 2.5 {
		t.Error("a curve does not start at 0 or does not have half of its top at the half point")
	}
	for _, x := range []float64{1e-6, 0.3, 2, 50, 1e6} {
		if a, b := Hill(x, 5, 2, 1), MichaelisMenten(x, 5, 2); off(a, b) > 1e-12 {
			t.Errorf("at %g Hill with n = 1 is %g, and Michaelis and Menten is %g", x, a, b)
		}
	}
	for _, n := range []float64{0.5, 1, 2, 2.8, 4} {
		dose := func(share float64) float64 {
			low, high := 0.0, 1e6
			for range 200 {
				if middle := (low + high) / 2; Hill(middle, 1, 3, n) < share {
					low = middle
				} else {
					high = middle
				}
			}
			return high
		}
		if got, want := dose(0.9)/dose(0.1), math.Pow(81, 1/n); off(got, want) > 1e-9 {
			t.Errorf("n = %g: the ratio of the doses is %g, want %g", n, got, want)
		}
	}
}

// sample gives the mean and the variance of the counts, with their standard
// errors.
func sample(x []float64) (mean, seMean, variance, seVariance float64) {
	n := float64(len(x))
	for _, v := range x {
		mean += v / n
	}
	var second, fourth float64
	for _, v := range x {
		q := (v - mean) * (v - mean)
		second += q / n
		fourth += q * q / n
	}
	return mean, math.Sqrt(second / n), second * n / (n - 1), math.Sqrt((fourth - second*second) / n)
}

// 10,000 runs of each set of rates are read at three times. The mean and the
// variance agree with the exact ones. The cases are: growth, decline, equal
// rates, and no deaths at all. At the time 0 all runs are equal, so the limit
// has 1e-9 more for rounding.
func TestBirthsAndDeaths(t *testing.T) {
	const runs, n0 = 10000, 10
	times := []float64{0, 1, 3}
	for i, c := range [][2]float64{{0.5, 0.3}, {0.3, 0.5}, {0.4, 0.4}, {0.4, 0}} {
		rng, x := source(uint64(i)), make([][]float64, len(times))
		for range runs {
			for j, n := range Watch(rng, []int{n0}, BirthsAndDeaths(c[0], c[1]), times) {
				x[j] = append(x[j], float64(n[0]))
			}
		}
		for j, at := range times {
			mean, variance := BirthsAndDeathsAt(at, n0, c[0], c[1])
			m, sm, v, sv := sample(x[j])
			if math.Abs(m-mean) > limit*sm+1e-9 || math.Abs(v-variance) > limit*sv+1e-9 {
				t.Errorf("rates %v, t = %g: mean %.4g and variance %.4g, want %.4g and %.4g", c, at, m, v, mean, variance)
			}
		}
	}
}

// By hand: with 5 molecules, k = 3 and g = 0.5 the rates are 3 and 2.5.
func TestMakeAndLose(t *testing.T) {
	r := MakeAndLose(3, 0.5)
	if a, b := r[0].Rate([]int{5}), r[1].Rate([]int{5}); a != 3 || b != 2.5 {
		t.Errorf("the rates are %g and %g, want 3 and 2.5", a, b)
	}
	if r[1].Rate([]int{0}) != 0 {
		t.Error("a molecule is lost where there is none")
	}
}

// Watch sees the same run as ssa.Run with the same seed: at each time, the
// numbers after the last event up to that time.
func TestWatchFollowsTheRun(t *testing.T) {
	type event struct {
		t float64
		n int
	}
	var events []event
	reactions := MakeAndLose(5, 1)
	ssa.Run(source(9), []int{2}, reactions, 20, func(at float64, n []int) { events = append(events, event{at, n[0]}) })
	times := []float64{0, 0.1, 0.1, 3, 7.5, 20}
	seen := Watch(source(9), []int{2}, reactions, times)
	if len(seen) != len(times) {
		t.Fatalf("%d numbers for %d times", len(seen), len(times))
	}
	for i, at := range times {
		want := 0
		for _, e := range events {
			if e.t <= at {
				want = e.n
			}
		}
		if seen[i][0] != want {
			t.Errorf("t = %g: %d, want %d", at, seen[i][0], want)
		}
	}
	// A population that dies out stays in the list to the end.
	if last := Watch(source(9), []int{3}, BirthsAndDeaths(0, 5), []float64{0, 100, 200}); len(last) != 3 || last[0][0] != 3 || last[2][0] != 0 {
		t.Errorf("a population that dies out gives %v", last)
	}
	if Watch(source(9), []int{3}, reactions, nil) != nil {
		t.Error("no times must give no numbers")
	}
}
