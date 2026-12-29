package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run.
func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

const runs = 40000

// play counts how often each worker is first, and adds up the times.
func play(rng *rand.Rand, workers int, law string, fast float64) (wins []float64, first, gap, close float64) {
	wins = make([]float64, workers)
	for range runs {
		w, a, b := search(rng, workers, 10, law, fast)
		wins[w] += 1.0 / runs
		first += a / runs
		gap += (b - a) / runs
		if b-a < 1 {
			close += 1.0 / runs
		}
	}
	return wins, first, gap, close
}

// Each of n equal workers is first in a share 1/n of the runs, with both laws
// of the times. Each share may be off by 4 standard errors. The test makes 58
// comparisons, so with new seeds a correct program fails about once in 270
// times.
func TestEachIsFirstEquallyOften(t *testing.T) {
	for _, law := range []string{"chance", "even"} {
		for _, n := range []int{2, 3, 4, 20} {
			wins, _, _, _ := play(source(uint64(n)), n, law, 1)
			want := 1 / float64(n)
			limit := 4 * math.Sqrt(want*(1-want)/runs)
			for i, got := range wins {
				if math.Abs(got-want) > limit {
					t.Errorf("%s, %d workers: worker %d is first in a share of %.4f, want %.4f within %.4f", law, n, i+1, got, want, limit)
				}
			}
		}
	}
}

// With the same chance in each year and a mean of 10 years, the first of n
// workers needs 10/n years in the mean. After that n - 1 workers go on, so the
// second one has the answer 10/(n - 1) years later in the mean, and within one
// year with the chance 1 - exp(-(n - 1)/10). The limits are 4 standard errors:
// for a time of this law the standard deviation is the mean.
func TestTheTimes(t *testing.T) {
	for _, n := range []int{2, 5, 10} {
		_, first, gap, close := play(source(1), n, "chance", 1)
		wantFirst, wantGap := 10/float64(n), 10/float64(n-1)
		wantClose := 1 - math.Exp(-1/wantGap)
		t.Logf("%d workers: first %.3f, want %.3f; gap %.3f, want %.3f; within a year %.3f, want %.3f", n, first, wantFirst, gap, wantGap, close, wantClose)
		if math.Abs(first-wantFirst) > 4*wantFirst/math.Sqrt(runs) {
			t.Errorf("%d workers: the first needs %.3f years, want %.3f", n, first, wantFirst)
		}
		if math.Abs(gap-wantGap) > 4*wantGap/math.Sqrt(runs) {
			t.Errorf("%d workers: the second comes %.3f years later, want %.3f", n, gap, wantGap)
		}
		if math.Abs(close-wantClose) > 4*math.Sqrt(wantClose*(1-wantClose)/runs) {
			t.Errorf("%d workers: a share of %.3f within one year, want %.3f", n, close, wantClose)
		}
	}
	// With even times from 0 to 20 years, the n times cut the 20 years into
	// n + 1 parts with the same mean.
	_, first, gap, _ := play(source(2), 4, "even", 1)
	if math.Abs(first-4) > 0.08 || math.Abs(gap-4) > 0.08 {
		t.Errorf("even times of 4 workers: %.3f and %.3f years, want 4 and 4 within 0.08", first, gap)
	}
}

// A worker who is f times as fast is first in a share f/(f + n - 1). The limit
// is 4 standard errors.
func TestAFasterWorker(t *testing.T) {
	for _, fast := range []float64{0.5, 2, 4} {
		wins, _, _, _ := play(source(3), 5, "chance", fast)
		total := 0.0
		for i, got := range wins {
			want := share(5, fast, i)
			total += want
			if math.Abs(got-want) > 4*math.Sqrt(want*(1-want)/runs) {
				t.Errorf("%g times as fast: worker %d is first in a share of %.4f, want %.4f", fast, i+1, got, want)
			}
		}
		if math.Abs(total-1) > 1e-12 {
			t.Errorf("the shares add up to %g, want 1", total)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"first.csv": 7, "gaps.csv": 23, "result.txt": 0, "summary.json": 0} {
		one, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		two, _ := os.ReadFile(filepath.Join(dirs[1], name))
		if string(one) != string(two) {
			t.Errorf("%s: two runs with one seed differ", name)
		}
		if got := strings.Count(string(one), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-workers", "1"}, {"-years", "0"}, {"-law", "odd"}, {"-fast", "0"}, {"-runs", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
