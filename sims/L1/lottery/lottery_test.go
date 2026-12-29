package main

import (
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"path/filepath"
	"slices"
	"strings"
	"testing"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// around gives the mean of the list and the standard error of the mean.
func around(list []float64) (mean, se float64) {
	n := float64(len(list))
	for _, x := range list {
		mean += x / n
	}
	for _, x := range list {
		se += (x - mean) * (x - mean)
	}
	return mean, math.Sqrt(se / (n - 1) / n)
}

// The fall of the chance that two trees differ, checked with no chance and no
// rounding. The test takes all forests of 5 trees with 3 species, all the trees
// that can die and all the parents. In fractions, the mean number of trees of
// each species does not change, and the mean of unlike is unlike times
// 1 - 2/(5 x 4) = 9/10, for each one of the 243 forests.
func TestEachForestOfFive(t *testing.T) {
	const trees, species = 5, 3
	pairs := func(forest []int) (differ int64) {
		for i := range forest {
			for j := range forest {
				if forest[i] != forest[j] {
					differ++
				}
			}
		}
		return differ
	}
	seen := 0
	for code := range 243 {
		forest := make([]int, trees)
		for i, c := 0, code; i < trees; i, c = i+1, c/species {
			forest[i] = c % species
		}
		var before, after [species]int64
		for _, s := range forest {
			before[s] += trees * (trees - 1) // the ways to pick a dead tree and a parent
		}
		sum := int64(0)
		for dead := range trees {
			for parent := range trees {
				if parent == dead {
					continue
				}
				next := slices.Clone(forest)
				next[dead] = forest[parent]
				sum += pairs(next)
				for _, s := range next {
					after[s]++
				}
			}
		}
		if before != after {
			t.Errorf("forest %v: the trees change from %v to %v", forest, before, after)
		}
		got, want := big.NewRat(sum, trees*(trees-1)), new(big.Rat).Mul(big.NewRat(9, 10), big.NewRat(pairs(forest), 1))
		if got.Cmp(want) != 0 {
			t.Errorf("forest %v: %v, want %v", forest, got, want)
		}
		seen++
	}
	if seen != 243 {
		t.Errorf("%d forests, want 243", seen)
	}
	if got := (lottery{trees, species, 0}).next(0.8); math.Abs(got-0.72) > 1e-15 {
		t.Errorf("the program has %g, want 0.72", got)
	}
}

// Over 2,000 forests the mean number of trees of a species does not change, and
// the chance that two trees differ and the number of species left have their
// exact values, with and with no seeds from outside.
func TestForests(t *testing.T) {
	at := []int{0, 500, 2000, 6000}
	for i, l := range []lottery{{60, 6, 0}, {60, 6, 0.05}, {40, 2, 0}} {
		rng, list := source(uint64(i)), make([][3][]float64, len(at))
		for range 2000 {
			for k, c := range l.follow(rng, at) {
				list[k][0] = append(list[k][0], float64(c[0]))
				list[k][1] = append(list[k][1], unlike(c))
				list[k][2] = append(list[k][2], float64(present(c)))
			}
		}
		exact := [3][]float64{slices.Repeat([]float64{float64(l.trees) / float64(l.species)}, len(at)), l.unlikeAfter(at), l.presentAfter(at)}
		for k, d := range at {
			for q, what := range []string{"trees of species 1", "two trees differ", "species left"} {
				mean, se := around(list[k][q])
				t.Logf("%v after %d deaths: %s %.4f (exact %.4f, standard error %.4f)", l, d, what, mean, exact[q][k], se)
				if math.Abs(mean-exact[q][k]) > limit*se+1e-9 {
					t.Errorf("%v after %d deaths: %s %g, want %g", l, d, what, mean, exact[q][k])
				}
			}
		}
	}
}

// The recursion agrees with the closed form (1 - 2/(J (J - 1)))^deaths. With
// seeds from outside, unlike comes to rest at the level worked by hand.
func TestUnlikeAfter(t *testing.T) {
	l := lottery{500, 10, 0}
	h := l.unlikeAfter([]int{0, 50000})
	if want := h[0] * math.Exp(50000*math.Log1p(-2.0/(500*499))); math.Abs(h[1]-want) > 1e-10 || math.Abs(h[0]-(1-49.0/499)) > 1e-12 {
		t.Errorf("from %g to %g, want %g", h[0], h[1], want)
	}
	l.outside = 0.01
	rest := l.unlikeAfter([]int{10000000})[0]
	if want := 0.01 * 0.9 / (1 - 0.99*(1-1.0/499)); math.Abs(rest-want) > 1e-9 {
		t.Errorf("at rest %g, want %g", rest, want)
	}
}

// With no seeds from outside one species wins in the end. A species with a
// quarter of the trees wins in a quarter of 10,000 forests, because no species
// is better than another.
func TestWinner(t *testing.T) {
	const forests = 10000
	l, rng, wins := lottery{12, 4, 0}, source(9), 0
	for range forests {
		c := l.follow(rng, []int{4000})[0]
		if present(c) != 1 {
			t.Fatalf("%d species after 4,000 deaths", present(c))
		}
		if c[0] == 12 {
			wins++
		}
	}
	share := float64(wins) / forests
	t.Logf("species 1 wins in %.4f of the forests", share)
	if math.Abs(share-0.25) > limit*math.Sqrt(0.25*0.75/forests) {
		t.Errorf("species 1 wins in %g of the forests", share)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-trees", "50", "-forests", "20", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"forest.csv": 103, "forests.csv": 103, "ranks.csv": 12, "summary.json": 0} {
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
	for _, args := range [][]string{{"-trees", "1"}, {"-species", "7"}, {"-outside", "NaN"}, {"-years", "1"}, {"-forests", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
