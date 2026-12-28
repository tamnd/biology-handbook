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

// The test makes every sequence of n sightings of S equally common kinds, for
// S up to 5 and n up to 6, and counts the kinds in each. The mean over all S^n
// sequences is exactly S(1 - (1 - 1/S)^n), as a fraction with no rounding.
func TestEverySequence(t *testing.T) {
	for kinds := 2; kinds <= 5; kinds++ {
		all := 1
		for n := 0; n <= 6; n++ {
			total := 0
			for code := range all {
				var seen [5]bool
				for c, j := code, 0; j < n; c, j = c/kinds, j+1 {
					if !seen[c%kinds] {
						seen[c%kinds] = true
						total++
					}
				}
			}
			mean := big.NewRat(int64(total), int64(all))
			missing := big.NewRat(1, 1)
			for range n {
				missing.Mul(missing, big.NewRat(int64(kinds-1), int64(kinds)))
			}
			want := new(big.Rat).Sub(big.NewRat(1, 1), missing)
			want.Mul(want, big.NewRat(int64(kinds), 1))
			if mean.Cmp(want) != 0 {
				t.Errorf("%d kinds, %d sightings: mean %s, want %s", kinds, n, mean.RatString(), want.RatString())
			}
			f, _ := want.Float64()
			if got := expected(even(kinds), n); math.Abs(got-f) > 1e-12 {
				t.Errorf("%d kinds, %d sightings: the program gives %g, want %g", kinds, n, got, f)
			}
			all *= kinds
		}
	}
}

// The same for three kinds with the shares 6/11, 3/11 and 2/11: the test adds
// up the chances of all sequences of 5 sightings, for the mean and the spread.
func TestUnevenByHand(t *testing.T) {
	const n = 5
	shares := uneven(3)
	for i, want := range []float64{6.0 / 11, 3.0 / 11, 2.0 / 11} {
		if math.Abs(shares[i]-want) > 1e-15 {
			t.Fatalf("share %d is %g, want %g", i+1, shares[i], want)
		}
	}
	var mean, squares float64
	for code := range 243 {
		p, count := 1.0, 0.0
		var seen [3]bool
		for c, j := code, 0; j < n; c, j = c/3, j+1 {
			p *= shares[c%3]
			if !seen[c%3] {
				seen[c%3] = true
				count++
			}
		}
		mean += p * count
		squares += p * count * count
	}
	if got := expected(shares, n); math.Abs(got-mean) > 1e-12 {
		t.Errorf("mean %g, want %g", got, mean)
	}
	if got, want := spread(shares, n), math.Sqrt(squares-mean*mean); math.Abs(got-want) > 1e-7 {
		t.Errorf("standard deviation %g, want %g", got, want)
	}
}

// The simulated observers agree with the exact mean at both places. With 4,000
// observers the mean may be off by 4 exact standard errors. With a new seed, a
// correct program fails one of the six comparisons about once in 2,600 times.
func TestObservers(t *testing.T) {
	const walks, limit = 4000, 4
	for name, shares := range map[string][]float64{"even": even(50), "uneven": uneven(50)} {
		rng := rand.New(rand.NewPCG(1, uint64(len(name))))
		sums := map[int]int{20: 0, 100: 0, 400: 0}
		for range walks {
			found := walk(rng, shares, 400)
			for n := range sums {
				sums[n] += found[n]
			}
		}
		for n, sum := range sums {
			got, want, se := float64(sum)/walks, expected(shares, n), spread(shares, n)/math.Sqrt(walks)
			t.Logf("%s, %d sightings: mean %.3f, want %.3f, limit %.3f", name, n, got, want, limit*se)
			if !(se > 0) || math.Abs(got-want) > limit*se {
				t.Errorf("%s, %d sightings: mean %g, want %g with standard error %g", name, n, got, want, se)
			}
		}
	}
}

// With the same number of kinds and more than one sighting, the uneven place
// always shows fewer kinds on average than the even one.
func TestUnevenIsSlower(t *testing.T) {
	for n := 2; n <= 1000; n++ {
		if a, b := expected(even(50), n), expected(uneven(50), n); b >= a {
			t.Fatalf("%d sightings: uneven %g, even %g", n, b, a)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-walks", "50", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"curves.csv": 83, "hours.csv": 22, "needed.csv": 6, "summary.json": 0} {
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
	for _, args := range [][]string{{"-kinds", "1"}, {"-rate", "0"}, {"-walks", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
