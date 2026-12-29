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

// For each number of people up to 7 and each number of places, the test lists
// all groups. Each person stands in C(n - 1, k - 1) of the C(n, k) groups, and
// this is the share k/n.
func TestEachPersonStandsInTheSameNumberOfGroups(t *testing.T) {
	for n := 1; n <= mostListed; n++ {
		for k := 1; k <= n; k++ {
			list := groups(n, k)
			if int64(len(list)) != choose(n, k).Int64() {
				t.Errorf("%d of %d people: %d groups, want %s", k, n, len(list), choose(n, k))
			}
			for person, stands := range standsIn(list, n) {
				if int64(stands) != choose(n-1, k-1).Int64() {
					t.Errorf("%d of %d people: person %d stands in %d groups, want %s", k, n, person+1, stands, choose(n-1, k-1))
				}
				if big.NewRat(int64(stands), int64(len(list))).Cmp(big.NewRat(int64(k), int64(n))) != 0 {
					t.Errorf("%d of %d people: the share is not k/n", k, n)
				}
			}
		}
	}
}

// orders gives all orders of the names 0 to n - 1.
func orders(n int) [][]int {
	if n == 0 {
		return [][]int{nil}
	}
	var all [][]int
	for _, o := range orders(n - 1) {
		for at := 0; at < n; at++ {
			all = append(all, append(append(append([]int(nil), o[:at]...), n-1), o[at:]...))
		}
	}
	return all
}

// The lot of the program, with no chance: 5 names in each of their 120 orders,
// 3 places, and every way in which a hand can take the slips, 5 x 4 x 3 = 60
// ways. In each order each person has a place in 36 of the 60 ways, which is
// 3/5, and each of the 10 groups comes 6 times.
func TestEveryLotInEveryOrder(t *testing.T) {
	all := orders(5)
	if len(all) != 120 {
		t.Fatalf("%d orders, want 120", len(all))
	}
	for _, names := range all {
		places, seen := make([]int, 5), map[int]int{}
		for way := range 60 {
			rest := way
			taken := lot(names, 3, func(m int) int {
				i := rest % m
				rest /= m
				return i
			})
			group := 0
			for _, person := range taken {
				places[person]++
				group |= 1 << person
			}
			seen[group]++
		}
		for person, x := range places {
			if x != 36 {
				t.Fatalf("order %v: person %d has a place in %d of 60 ways, want 36", names, person, x)
			}
		}
		if len(seen) != 10 {
			t.Fatalf("order %v: %d groups, want 10", names, len(seen))
		}
		for _, x := range seen {
			if x != 6 {
				t.Fatalf("order %v: a group comes %d times, want 6", names, x)
			}
		}
	}
}

func far(won []int, rounds, n, k int) int {
	p := float64(k) / float64(n)
	return farFrom(won, rounds, p, 4*math.Sqrt(p*(1-p)/float64(rounds)))
}

// In 10 runs of 20,000 rounds each share of a lot lies within 4 standard
// errors of 3/10, in both orders. With new seeds, a correct program would fail
// one of the 200 comparisons about once in 80 times. The queue and the
// committee are outside for at least 5 of the 10 people in each run.
func TestLotIsFairAndTheOthersAreNot(t *testing.T) {
	const n, k, rounds = 10, 3, 20000
	names := inOrder(n)
	for seed := range uint64(10) {
		rng := source(seed)
		one := play(rounds, n, func() []int { return lot(names, k, rng.IntN) })
		two := play(rounds, n, func() []int { return lot(backwards(names), k, rng.IntN) })
		if a, b := far(one, rounds, n, k), far(two, rounds, n, k); a+b > 0 {
			t.Errorf("seed %d: %d and %d people are far from 3/10 in a lot", seed, a, b)
		}
		q := play(rounds, n, func() []int { return queue(rng, n, k, 60) })
		c := play(rounds, n, func() []int { return committee(rng, committeeWeights(n, 3), k) })
		if a, b := far(q, rounds, n, k), far(c, rounds, n, k); a < 5 || b < 5 {
			t.Errorf("seed %d: only %d people of the queue and %d of the committee are far from 3/10", seed, a, b)
		}
	}
}

// exactCommittee works out the chance of each person with every order in which
// the places can be given.
func exactCommittee(weights []float64, k int) []float64 {
	chance := make([]float64, len(weights))
	var give func(left []float64, k int, p float64)
	give = func(left []float64, k int, p float64) {
		if k == 0 {
			return
		}
		sum := 0.0
		for _, x := range left {
			sum += x
		}
		for i, x := range left {
			if x == 0 {
				continue
			}
			rest := append([]float64(nil), left...)
			rest[i] = 0
			chance[i] += p * x / sum
			give(rest, k-1, p*x/sum)
		}
	}
	give(weights, k, 1)
	return chance
}

// The draws of the committee agree with the exact chance of each person. By
// hand, for 2 places among A, B and A with weight 3 for A: B gets the first
// place with chance 1/7, and the second one with 6/7 x 1/4, together 5/14.
func TestCommitteeAgainstTheExactChance(t *testing.T) {
	if got := exactCommittee(committeeWeights(3, 3), 2)[1]; math.Abs(got-5.0/14) > 1e-12 {
		t.Errorf("person 2 of 3 has chance %g, want 5/14", got)
	}
	const n, k, rounds = 10, 3, 100000
	weights, rng := committeeWeights(n, 3), source(1)
	won := play(rounds, n, func() []int { return committee(rng, weights, k) })
	sum := 0.0
	for person, p := range exactCommittee(weights, k) {
		sum += p
		if off := math.Abs(float64(won[person])/rounds-p) / math.Sqrt(p*(1-p)/rounds); off > 4 {
			t.Errorf("person %d: %d of %d rounds, want the share %.4f, off by %.1f standard errors", person+1, won[person], rounds, p, off)
		}
	}
	if math.Abs(sum-k) > 1e-12 {
		t.Errorf("the chances add up to %g, want the %d places", sum, k)
	}
	for _, p := range exactCommittee(committeeWeights(n, 1), k) {
		if math.Abs(p-0.3) > 1e-12 {
			t.Errorf("with equal weights a person has chance %g, want 0.3", p)
		}
	}
	t.Logf("group A %.4f, group B %.4f", exactCommittee(weights, k)[0], exactCommittee(weights, k)[1])
}

// When all people leave home at the same moment, the three who live nearest
// always get the places. In the usual queue person 1 has more places than
// person 5, and person 5 has more than person 9. Persons 1 to 3 arrive within
// 90 minutes at the latest, so person 9, at 90 minutes, never gets a place.
func TestQueue(t *testing.T) {
	const n, k, rounds = 10, 3, 20000
	rng := source(1)
	for person, x := range play(rounds, n, func() []int { return queue(rng, n, k, 0) }) {
		if want := person < 3; want != (x == rounds) || want == (x == 0) {
			t.Errorf("person %d gets a place in %d of %d rounds", person+1, x, rounds)
		}
	}
	won := play(rounds, n, func() []int { return queue(rng, n, k, 60) })
	if !(won[0] > won[4] && won[4] > won[8]) || won[8] != 0 || won[9] != 0 {
		t.Errorf("the queue does not follow the distance: %v", won)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-rounds", "1000", "-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"shares.csv": 12, "groups.csv": 7, "result.txt": 0, "summary.json": 0} {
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
	for _, args := range [][]string{{"-people", "1"}, {"-places", "0"}, {"-places", "10"}, {"-weight", "0"}, {"-weight", "NaN"}, {"-late", "-1"}, {"-rounds", "1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
