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

// The seeds are fixed, so each test gives the same result on each run.
func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

func same(t *testing.T, what string, got, want *big.Rat) {
	t.Helper()
	if got.Cmp(want) != 0 {
		t.Errorf("%s: %s, want %s", what, got.RatString(), want.RatString())
	}
}

func about(t *testing.T, what string, got *big.Rat, want, within float64) {
	t.Helper()
	x, _ := got.Float64()
	if math.Abs(x/want-1) > within {
		t.Errorf("%s: %g, want about %g", what, x, want)
	}
}

// With two equally common forms the chance is 3/8 for unrelated people and
// 19/32 for full siblings, with no rounding.
func TestEquallyCommonForms(t *testing.T) {
	half := big.NewRat(1, 2)
	same(t, "unrelated", unrelated(half), big.NewRat(3, 8))
	same(t, "siblings", fullSiblings(half), big.NewRat(19, 32))
	about(t, "(3/8)^30", power(unrelated(half), 30), 1.66e-13, 0.005)
	about(t, "(19/32)^30", power(fullSiblings(half), 30), 1.61e-7, 0.005)
	about(t, "siblings over unrelated", power(big.NewRat(19, 12), 30), 1e6, 0.05)
}

// The test makes every way in which four copies can fall for two unrelated
// people, and every family of four copies with every way to hand them on. Each
// way has its exact weight.
func TestEveryPairAndEveryFamily(t *testing.T) {
	for _, q := range []*big.Rat{big.NewRat(1, 2), big.NewRat(1, 10), big.NewRat(2, 3)} {
		strangers, siblings := new(big.Rat), new(big.Rat)
		for way := range 16 {
			c := [4]int{way & 1, way >> 1 & 1, way >> 2 & 1, way >> 3 & 1}
			weight := one()
			for _, form := range c {
				if form == 1 {
					weight.Mul(weight, q)
				} else {
					weight.Mul(weight, new(big.Rat).Sub(one(), q))
				}
			}
			if c[0]+c[1] == c[2]+c[3] {
				strangers.Add(strangers, weight)
			}
			agree := 0 // of the 16 ways to hand the copies on
			for hand := range 16 {
				first := c[hand&1] + c[2+hand>>1&1]
				second := c[hand>>2&1] + c[2+hand>>3&1]
				if first == second {
					agree++
				}
			}
			siblings.Add(siblings, weight.Mul(weight, big.NewRat(int64(agree), 16)))
		}
		same(t, "unrelated, q = "+q.RatString(), unrelated(q), strangers)
		same(t, "siblings, q = "+q.RatString(), fullSiblings(q), siblings)
	}
}

// For k = 1 to 4 markers with two equally common forms the test makes every
// pair of people, 16^k ways, and counts the pairs that agree: 6^k of them.
func TestProductOverMarkers(t *testing.T) {
	ways := 1
	for k := 1; k <= 4; k++ {
		ways *= 16
		agree := 0
		for way := range ways {
			all := true
			for w, m := way, 0; m < k; w, m = w/16, m+1 {
				all = all && w&1+w>>1&1 == w>>2&1+w>>3&1
			}
			if all {
				agree++
			}
		}
		same(t, "every pair", power(unrelated(big.NewRat(1, 2)), k), big.NewRat(int64(agree), int64(ways)))
	}
}

// A marker with a rare form tells less. With q = 1/10 the chance is 0.6886,
// and 3/8 is the smallest chance that a marker with two forms can have.
func TestRareFormsAgreeMoreOften(t *testing.T) {
	least := big.NewRat(3, 8)
	tenth := unrelated(big.NewRat(1, 10))
	same(t, "q = 1/10", tenth, big.NewRat(3443, 5000))
	if tenth.Cmp(least) <= 0 {
		t.Error("with q = 1/10 the chance is not above 3/8")
	}
	for i := int64(1); i < 200; i++ {
		q := big.NewRat(i, 200)
		if c := unrelated(q).Cmp(least); c < 0 || (c == 0) != (i == 100) {
			t.Errorf("q = %s: the smallest chance is not at 1/2", q.RatString())
		}
		if fullSiblings(q).Cmp(unrelated(q)) <= 0 {
			t.Errorf("q = %s: siblings do not agree more often than unrelated people", q.RatString())
		}
	}
}

// The draws agree with the exact chance for 1 to 8 markers, for unrelated
// people and siblings, with q = 1/2 and q = 1/10. There are 200,000 pairs in
// each of the 32 comparisons, and a count may be off by 4 standard errors. With
// new seeds, a correct program would fail one of them about once in 500 times.
func TestDraws(t *testing.T) {
	const pairs = 200000
	rng, most := source(1), 0.0
	for _, q := range []*big.Rat{big.NewRat(1, 2), big.NewRat(1, 10)} {
		for k := 1; k <= mostDrawn; k++ {
			_, a := compare(count(rng, drawStrangers, q, k, pairs), pairs, power(unrelated(q), k))
			_, b := compare(count(rng, drawSiblings, q, k, pairs), pairs, power(fullSiblings(q), k))
			if math.Abs(a) > 4 || math.Abs(b) > 4 {
				t.Errorf("q = %s, %d markers: off by %.1f and %.1f standard errors", q.RatString(), k, a, b)
			}
			most = max(most, math.Abs(a), math.Abs(b))
		}
	}
	t.Logf("the largest distance is %.2f standard errors", most)
}

// Three people make 3 pairs, and a million people make 499,999,500,000.
func TestPairsInACrowd(t *testing.T) {
	same(t, "3 people", pairsIn(3), big.NewRat(3, 1))
	same(t, "a million people", pairsIn(1000000), big.NewRat(499999500000, 1))
}

func TestShort(t *testing.T) {
	for want, r := range map[string]*big.Rat{
		"0.375": big.NewRat(3, 8), "1.7 x 10^-13": power(big.NewRat(3, 8), 30), "1.6 x 10^-7": power(big.NewRat(19, 32), 30), "1,234,567": big.NewRat(1234567, 1),
	} {
		if got := short(r); got != want {
			t.Errorf("%s, want %s", got, want)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-pairs", "1000", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"exact.csv": 7, "draws.csv": 10, "result.txt": 0, "summary.json": 0} {
		first, err := os.ReadFile(filepath.Join(dirs[0], name))
		if err != nil {
			t.Fatal(err)
		}
		second, _ := os.ReadFile(filepath.Join(dirs[1], name))
		if string(first) != string(second) {
			t.Errorf("%s: two runs with one seed differ", name)
		}
		if got := strings.Count(string(first), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-q", "0"}, {"-q", "1"}, {"-q", "x"}, {"-q", "1/0"}, {"-q", "1e-9"}, {"-markers", "0"}, {"-crowd", "1"}, {"-pairs", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
