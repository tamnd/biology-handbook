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

// For 30 tosses, 20 right calls or more come by luck in 53,009,102 of the
// 1,073,741,824 ways that the coin can fall. This is 4.94 in 100. With 19 right
// calls it would be 10 in 100, above the limit of 5.
func TestTheLimit(t *testing.T) {
	if got := needed(30, 5); got != 20 {
		t.Errorf("a charm needs %d right calls, want 20", got)
	}
	if got, want := atLeast(30, 20, 50), 53009102.0/(1<<30); math.Abs(got-want) > 1e-15 {
		t.Errorf("the chance is %g, want %g", got, want)
	}
	for tosses := 10; tosses <= 200; tosses++ {
		n := needed(tosses, 5)
		if atLeast(tosses, n, 50) > 0.05 || atLeast(tosses, n-1, 50) <= 0.05 {
			t.Errorf("%d tosses: %d right calls is not the limit", tosses, n)
		}
	}
}

// With 10 tosses the test makes all 1,024 ways that the coin can fall and
// counts them.
func TestAllWays(t *testing.T) {
	var ways [11]int
	for way := range 1024 {
		n := 0
		for ; way > 0; way /= 2 {
			n += way % 2
		}
		ways[n]++
	}
	for n, count := range ways {
		if got := exactly(10, n, 50); got != float64(count)/1024 {
			t.Errorf("%d right calls: %g, want %d of 1024", n, got, count)
		}
	}
}

// Of 10,000 charms that do nothing, 494 look useful on average, about one in
// twenty. The number in one run may be off by 4 standard deviations of
// sqrt(10000 p (1 - p)) = 21.7, so it is from 407 to 580. The test makes 20
// runs. With new seeds, a correct program fails one of them about once in 800
// times. The mean of the 20 runs may be off by 4 x 21.7/sqrt(20) = 19.
func TestOneInTwenty(t *testing.T) {
	const charms, runs = 10000, 20
	p := atLeast(30, 20, 50)
	sd := math.Sqrt(charms * p * (1 - p))
	total := 0
	for seed := range uint64(runs) {
		rng := source(seed)
		useful := 0
		for range charms {
			if test(rng, 30, 50) >= 20 {
				useful++
			}
		}
		if math.Abs(float64(useful)-charms*p) > 4*sd {
			t.Errorf("seed %d: %d charms look useful, want %.0f with standard deviation %.1f", seed, useful, charms*p, sd)
		}
		total += useful
	}
	mean := float64(total) / runs
	t.Logf("mean %.1f, want %.1f, limit %.1f", mean, charms*p, 4*sd/math.Sqrt(runs))
	if math.Abs(mean-charms*p) > 4*sd/math.Sqrt(runs) {
		t.Errorf("on average %g charms look useful, want %g", mean, charms*p)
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
	for name, lines := range map[string]int{"rounds.csv": 5, "calls.csv": 0, "result.txt": 0, "summary.json": 0} {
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
	for _, args := range [][]string{{"-charms", "0"}, {"-tosses", "5"}, {"-limit", "0"}, {"-right", "101"}, {"-rounds", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
