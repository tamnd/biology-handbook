package main

import (
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"path/filepath"
	"sort"
	"strings"
	"testing"
)

// The seeds are fixed. The limit is 4 standard errors: with a new seed, a
// correct program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 9)) }

// The range is cut into m equal cells, and the test makes every way to put n
// finds into them. For each way the gap lies between the cells after the last
// find and one cell more. So the mean gap lies between two fractions that are 1/m
// apart, and 1/(n + 1) must lie between them too. No chance is used.
func TestEveryPlaceInCells(t *testing.T) {
	for n, m := range map[int]int{1: 2000, 2: 500, 3: 60, 4: 24, 5: 12, 6: 8} {
		ways := 1
		for range n {
			ways *= m
		}
		total := int64(0)
		for code := range ways {
			last := 0
			for c, j := code, 0; j < n; c, j = c/m, j+1 {
				last = max(last, c%m)
			}
			total += int64(m - 1 - last)
		}
		low := big.NewRat(total, int64(ways)*int64(m))
		high := new(big.Rat).Add(low, big.NewRat(1, int64(m)))
		want := big.NewRat(1, int64(n+1))
		if low.Cmp(want) > 0 || high.Cmp(want) < 0 {
			t.Errorf("%d finds: the mean gap lies from %s to %s, and 1/%d does not", n, low.FloatString(4), high.FloatString(4), n+1)
		}
		if f, _ := want.Float64(); math.Abs(meanGap(n, 1)-f) > 1e-15 {
			t.Errorf("%d finds: the program gives %g, want %g", n, meanGap(n, 1), f)
		}
	}
}

// The mean and the spread of 20,000 gaps have their exact values for 1 to 99
// finds. The two ways to make the finds agree.
func TestMeanGap(t *testing.T) {
	const species, L = 20000, 10.0
	for i, n := range []int{1, 2, 4, 9, 19, 49, 99} {
		rng := source(uint64(i))
		list := make([]float64, species)
		for j := range list {
			if j%2 == 0 {
				list[j] = gap(rng, n, L)
			} else {
				list[j] = beforeEnd(rng, n, L)[0]
			}
			if list[j] < 0 || list[j] > L {
				t.Fatalf("a gap of %g lies outside the range", list[j])
			}
		}
		got, sd := average(list), deviation(list)
		t.Logf("%d finds: mean gap %.4f, exact %.4f; spread %.4f, exact %.4f", n, got, L/float64(n+1), sd, spread(n, L))
		if math.Abs(got-L/float64(n+1)) > limit*spread(n, L)/math.Sqrt(species) {
			t.Errorf("%d finds: mean gap %g, want %g", n, got, L/float64(n+1))
		}
		if math.Abs(sd/spread(n, L)-1) > 0.05 {
			t.Errorf("%d finds: spread %g, want %g", n, sd, spread(n, L))
		}
	}
}

// The gaps have the exact distribution 1 - (1 - d/L)^n. The largest distance
// between the two curves is below the limit of Kolmogorov, which a correct
// program passes by chance 1 time in 10,000.
func TestDistributionOfGaps(t *testing.T) {
	const species = 10000
	for i, n := range []int{1, 9, 50} {
		rng := source(uint64(20 + i))
		list := make([]float64, species)
		for j := range list {
			list[j] = gap(rng, n, 1)
		}
		sort.Float64s(list)
		worst := 0.0
		for j, g := range list {
			worst = max(worst, math.Abs(seems(n, g)-float64(j)/species), math.Abs(seems(n, g)-float64(j+1)/species))
		}
		t.Logf("%d finds: largest distance %.4f", n, worst)
		if worst > 2.23/math.Sqrt(species) {
			t.Errorf("%d finds: largest distance %g", n, worst)
		}
	}
}

// Fifty species end on one day in each of 2,000 worlds. All are alive at each
// time before the end, but the mean number with a later find falls step by step,
// and it has its exact value at each step. In no world do all last finds lie in
// the last hundredth of the range.
func TestOneDayLooksLikeAFade(t *testing.T) {
	const worlds, species, n = 2000, 50, 9
	rng := source(30)
	shares := []float64{0.5, 0.3, 0.2, 0.1, 0.05, 0.01}
	sums := make([]float64, len(shares))
	for range worlds {
		gaps := make([]float64, species)
		for i := range gaps {
			gaps[i] = gap(rng, n, 1)
		}
		for i, d := range shares {
			sums[i] += float64(later(gaps, d)) / worlds
		}
		if later(gaps, 0.01) == species {
			t.Fatal("all last finds lie in the last hundredth")
		}
		if later(gaps, 0) != 0 {
			t.Fatal("a find lies after the end")
		}
	}
	for i, d := range shares {
		p := seems(n, d)
		se := math.Sqrt(species * p * (1 - p) / worlds)
		t.Logf("%g of the range before the end: %.2f species with a later find, exact %.2f", d, sums[i], species*p)
		if math.Abs(sums[i]-species*p) > limit*se {
			t.Errorf("%g before the end: %g species, want %g", d, sums[i], species*p)
		}
		if i > 0 && sums[i] >= sums[i-1] {
			t.Errorf("the number does not fall at %g before the end", d)
		}
	}
}

// With more finds the fade becomes a cliff: at one tenth of the range before the
// end, 61 percent of the species with 9 finds still have a later one, and more
// than 99.99 percent of the species with 99.
func TestMoreFindsMakeACliff(t *testing.T) {
	if p := seems(9, 0.1); math.Abs(p-0.6126) > 0.00005 {
		t.Errorf("9 finds: %g", p)
	}
	if p := seems(99, 0.1); p < 0.9999 {
		t.Errorf("99 finds: %g", p)
	}
	for n := 1; n < 500; n++ {
		if meanGap(n+1, 1) >= meanGap(n, 1) || seems(n+1, 0.1) < seems(n, 0.1) {
			t.Fatalf("%d finds are worse than %d", n+1, n)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := [2]string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-species", "20", "-finds", "5", "-repeats", "100", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"finds.csv": 102, "fade.csv": 53, "gaps.csv": 9, "summary.json": 0} {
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
	for _, args := range [][]string{{"-species", "0"}, {"-finds", "0"}, {"-range", "NaN"}, {"-range", "0"}, {"-repeats", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
