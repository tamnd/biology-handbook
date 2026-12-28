package main

import (
	"math"
	"math/bits"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run. A path
// is a whole number, so a test of a path permits no error. Only the test of the
// mean of keys by chance has a limit: 4 standard errors. With a new seed, a
// correct program fails one comparison with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

func cards(t *testing.T) *table {
	t.Helper()
	c, err := parse(strings.NewReader(string(animalsCSV)))
	if err != nil {
		t.Fatal(err)
	}
	return c
}

// follow checks that a key is a key: each question splits its group, and each
// animal comes to an end of its own.
func follow(t *testing.T, k *node, ends *uint64) {
	t.Helper()
	if k.yes == nil {
		if bits.OnesCount64(k.group) != 1 || *ends&k.group != 0 {
			t.Fatalf("an end holds the group %b", k.group)
		}
		*ends |= k.group
		return
	}
	if k.yes.group == 0 || k.no.group == 0 || k.yes.group|k.no.group != k.group || k.yes.group&k.no.group != 0 {
		t.Fatalf("a question splits %b into %b and %b", k.group, k.yes.group, k.no.group)
	}
	follow(t, k.yes, ends)
	follow(t, k.no, ends)
}

// The bound in whole numbers is the logarithm in base 2, rounded up.
func TestBound(t *testing.T) {
	for n := 1; n <= 64; n++ {
		if want := int(math.Ceil(math.Log2(float64(n)) - 1e-12)); bound(n) != want {
			t.Errorf("bound(%d) = %d, want %d", n, bound(n), want)
		}
	}
	if bound(10) != 4 {
		t.Errorf("bound(10) = %d, want 4", bound(10))
	}
}

// For 1 to 8 species the test makes every key that is possible, with a
// question for each split of each group: 1 x 3 x 5 x ... x (2n - 3) keys, which
// is 135,135 keys for 8 species. None has a longest path below the bound, some
// reach it, and the greatest longest path is n - 1.
func TestEveryKey(t *testing.T) {
	want := 1
	for n := 1; n <= 8; n++ {
		if n > 2 {
			want *= 2*n - 3
		}
		keys := everyKey(n)
		if len(keys) != want {
			t.Errorf("%d species: %d keys, want %d", n, len(keys), want)
		}
		low, high := math.MaxInt, 0
		for _, k := range keys {
			var ends uint64
			follow(t, k, &ends)
			if bits.OnesCount64(ends) != n {
				t.Fatalf("%d species: a key has %d ends", n, bits.OnesCount64(ends))
			}
			l, _ := k.paths()
			low, high = min(low, l), max(high, l)
		}
		t.Logf("%d species: %d keys, longest path from %d to %d, bound %d", n, len(keys), low, high, bound(n))
		if low != bound(n) || high != n-1 {
			t.Errorf("%d species: the longest path is from %d to %d, want from %d to %d", n, low, high, bound(n), n-1)
		}
	}
}

// All 40,320 orders of the eight traits of the card game give a key. None has a
// longest path below 4, the bound for 10 animals.
func TestAllOrdersOfTheCards(t *testing.T) {
	c := cards(t)
	made, low, high := 0, math.MaxInt, 0
	orders(len(c.traits), func(order []int) {
		l, _ := c.build(c.all(), c.inOrder(order)).paths()
		low, high = min(low, l), max(high, l)
		made++
	})
	t.Logf("%d orders, longest path from %d to %d", made, low, high)
	if made != factorial(8) || low < bound(10) {
		t.Errorf("%d orders with a longest path from %d, want %d orders and at least %d", made, low, factorial(8), bound(10))
	}
}

// The halving rule reaches the bound when each group can be cut in half. The
// test takes a line of 1 to 64 animals. The mean path is then the least that is
// possible: with k = the logarithm rounded down, it is k + 2(n - 2^k)/n.
func TestHalvingReachesTheBound(t *testing.T) {
	for n := 1; n <= 64; n++ {
		row := line(n)
		k := row.build(row.all(), row.halve)
		var ends uint64
		follow(t, k, &ends)
		longest, total := k.paths()
		down := bits.Len(uint(n)) - 1
		if want := n*down + 2*(n-1<<down); longest != bound(n) || total != want {
			t.Errorf("%d animals: longest path %d and sum %d, want %d and %d", n, longest, total, bound(n), want)
		}
	}
	c := cards(t)
	if l, total := c.build(c.all(), c.halve).paths(); l != 4 || total != 34 {
		t.Errorf("the ten cards: longest path %d and sum %d, want 4 and 34", l, total)
	}
}

// No key by chance goes below the bound. The test makes 200 tables with random
// answers for 2 to 64 animals and 20 keys for each table, 4,000 keys.
func TestChanceNeverBeatsTheBound(t *testing.T) {
	rng := source(1)
	for range 200 {
		n := 2 + rng.IntN(63)
		row := line(n) // the questions of the line make sure that a key exists
		for range 20 {
			row.traits = append(row.traits, "random")
			row.yes = append(row.yes, rng.Uint64()&row.all())
		}
		for range 20 {
			k := row.build(row.all(), row.byChance(rng))
			var ends uint64
			follow(t, k, &ends)
			if l, _ := k.paths(); l < bound(n) || l > n-1 || ends != row.all() {
				t.Fatalf("%d animals: a key by chance has the longest path %d", n, l)
			}
		}
	}
}

// For animals in a line, a key by chance has the mean path 2(1 + 1/2 + ... +
// 1/n) - 2. This is a known result on search trees that are built in a random
// order. The test makes 20,000 keys for each n. The standard error comes from
// their spread and is below 0.005, so the mean may be off by at most 0.02. All
// keys for 3 animals have one mean path, so the smallest n is 4.
func TestMeanPathByChance(t *testing.T) {
	const runs = 20000
	for _, n := range []int{4, 10, 30} {
		rng, row := source(uint64(n)), line(n)
		var sum, squares float64
		for range runs {
			_, total := row.build(row.all(), row.byChance(rng)).paths()
			m := mean(total, n)
			sum += m
			squares += m * m
		}
		got := sum / runs
		se := math.Sqrt((squares/runs - got*got) / (runs - 1))
		t.Logf("%d animals: mean path %.4f, want %.4f, limit %.4f", n, got, chanceMean(n), limit*se)
		if !(se > 0 && se < 0.005) || math.Abs(got-chanceMean(n)) > limit*se {
			t.Errorf("%d animals: mean path %g, want %g with standard error %g", n, got, chanceMean(n), se)
		}
	}
}

func TestBadTables(t *testing.T) {
	for name, text := range map[string]string{
		"same answers": "animal,scientific_name,legs\ncat,Felis catus,yes\ndog,Canis familiaris,yes\n",
		"no answer":    "animal,scientific_name,legs\ncat,Felis catus,perhaps\n",
		"no traits":    "animal,scientific_name\ncat,Felis catus\n",
		"no animals":   "animal,scientific_name,legs\n",
	} {
		if _, err := parse(strings.NewReader(text)); err == nil {
			t.Errorf("no error for a table with %s", name)
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-runs", "100", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	// A key of 10 animals has 9 questions and 10 ends, so three keys have 57 rows.
	for name, lines := range map[string]int{"keys.csv": 59, "every-key.csv": 9, "sizes.csv": 66, "orders.csv": 0, "chance.csv": 0, "summary.json": 0} {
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
	if err := run([]string{"-runs", "1"}, &b); err == nil {
		t.Error("no error for one run")
	}
}
