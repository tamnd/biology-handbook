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

var (
	half = big.NewRat(1, 2)
	zero = new(big.Rat)
)

// The table of places is right as chemistry: of the six carbons that go into a
// turn, two leave, and the four others fill the four places of the next
// oxaloacetate, once each. Both ways of reading succinate are the same list,
// forwards and backwards. The two carbons of the acetyl group both stay.
func TestEachTurnMovesSixCarbons(t *testing.T) {
	for way := range 2 {
		filled, out := map[place]int{}, 0
		for _, to := range after {
			if to[way] == gone {
				out++
			} else {
				filled[to[way]]++
			}
		}
		if len(after) != 6 || out != 2 || len(filled) != 4 {
			t.Errorf("way %d: %d carbons, %d leave, %d places filled", way, len(after), out, len(filled))
		}
	}
	for from, to := range after {
		if to[0] != gone && to[0]+to[1] != 5 {
			t.Errorf("from place %d: the places %d and %d are not mirror images", from, to[0], to[1])
		}
	}
	if after[methyl][0] == gone || after[carbonyl][0] == gone {
		t.Error("a carbon of the acetyl group leaves in its first turn")
	}
}

// The proposition of the chapter. The carbonyl label is there after the first
// turn and gone after the second. The methyl label is whole for two turns, and
// (1/2)^(n-2) is left after n turns. The numbers are equal as fractions.
func TestLabelAfterNTurns(t *testing.T) {
	const turns = 40
	c, m := exact(carbonyl, turns, half, zero), exact(methyl, turns, half, zero)
	want := big.NewRat(1, 1)
	for n := range turns + 1 {
		if n > 2 {
			want = mul(want, half)
		}
		if got := m[n].inside(); got.Cmp(want) != 0 {
			t.Errorf("methyl label after %d turns: %s, want %s", n, got.RatString(), want.RatString())
		}
		wantCarbonyl := int64(1)
		if n >= 2 {
			wantCarbonyl = 0
		}
		if got := c[n].inside(); got.Cmp(big.NewRat(wantCarbonyl, 1)) != 0 {
			t.Errorf("carbonyl label after %d turns: %s, want %d", n, got.RatString(), wantCarbonyl)
		}
	}
	// All of the carbonyl label is in the carbon dioxide of the second turn.
	if c[1].co2.Sign() != 0 || c[2].co2.Cmp(one()) != 0 {
		t.Error("the carbonyl label does not leave in the second turn")
	}
}

// The same shares from a list of all coins: with 10 turns there are 1,024 rows
// of heads and tails, each as likely as the next one. The test counts the rows
// in which the label is still there.
func TestAllRowsOfCoins(t *testing.T) {
	const turns = 10
	for _, start := range []place{carbonyl, methyl} {
		var count [turns + 1]int64
		for coins := range 1 << turns {
			at := start
			count[0]++
			for n := 1; n <= turns; n++ {
				if at = after[at][coins>>(n-1)&1]; at == gone {
					break
				}
				count[n]++
			}
		}
		for n, l := range exact(start, turns, half, zero) {
			if want := big.NewRat(count[n], 1<<turns); l.inside().Cmp(want) != 0 {
				t.Errorf("start %d, turn %d: %s, and the rows of coins say %s", start, n, l.inside().RatString(), want.RatString())
			}
		}
	}
}

// No label is made or lost: what is in the cycle, in the carbon dioxide and on
// other paths is 1 after each turn. A share x that leaves in each turn
// multiplies what is left after n turns by (1 - x)^n.
func TestNothingIsLost(t *testing.T) {
	for _, turned := range []*big.Rat{zero, big.NewRat(1, 3), half, one()} {
		for _, leave := range []*big.Rat{zero, big.NewRat(1, 10), big.NewRat(2, 7), one()} {
			for _, start := range []place{carbonyl, methyl} {
				closed := exact(start, 12, turned, zero)
				factor := one()
				for n, l := range exact(start, 12, turned, leave) {
					if sum := add(l.inside(), add(l.co2, l.away)); sum.Cmp(one()) != 0 {
						t.Errorf("turned %s, leave %s, turn %d: the sum is %s", turned.RatString(), leave.RatString(), n, sum.RatString())
					}
					if n > 0 {
						factor = mul(factor, new(big.Rat).Sub(one(), leave))
					}
					if want := mul(closed[n].inside(), factor); l.inside().Cmp(want) != 0 {
						t.Errorf("turned %s, leave %s, turn %d: %s, want %s", turned.RatString(), leave.RatString(), n, l.inside().RatString(), want.RatString())
					}
				}
			}
		}
	}
}

// If succinate were always read straight, the whole methyl label would leave in
// the third turn. So the halving is the mark of the symmetric molecule.
func TestWithoutTheCoinNothingHalves(t *testing.T) {
	for n, l := range exact(methyl, 6, zero, zero) {
		want := int64(1)
		if n >= 3 {
			want = 0
		}
		if l.inside().Cmp(big.NewRat(want, 1)) != 0 {
			t.Errorf("turn %d: %s is left, want %d", n, l.inside().RatString(), want)
		}
	}
}

// The single molecules agree with the exact shares. For each of 200 seeds the
// test takes 2,000 molecules with a methyl label. The number that is left after
// n turns has the binomial distribution, so its distance from the mean, divided
// by the standard deviation, has the mean 0 and the mean square 1.
//
// The mean of 200 such values has the standard deviation 1/sqrt(200) = 0.071,
// and their mean square has the standard deviation sqrt(2/200) = 0.1. The test
// permits 5 standard deviations. For 12 comparisons the chance of a false alarm
// is below 1 in 10,000.
func TestSingleMolecules(t *testing.T) {
	const seeds, molecules, turns = 200, 2000, 8
	shares := exact(methyl, turns, half, zero)
	var sum, squares [turns + 1]float64
	for seed := range uint64(seeds) {
		rng := rand.New(rand.NewPCG(seed, 1))
		for n, count := range left(rng, methyl, turns, molecules, 0.5, 0) {
			p, _ := shares[n].inside().Float64()
			if n <= 2 {
				if count != molecules {
					t.Fatalf("seed %d: %d of %d are left after %d turns", seed, count, molecules, n)
				}
				continue
			}
			z := (float64(count) - molecules*p) / math.Sqrt(molecules*p*(1-p))
			sum[n] += z / seeds
			squares[n] += z * z / seeds
		}
		if count := left(rng, carbonyl, 2, 100, 0.5, 0); count[1] != 100 || count[2] != 0 {
			t.Fatalf("seed %d: the carbonyl label counts %v", seed, count)
		}
	}
	for n := 3; n <= turns; n++ {
		t.Logf("turn %d: mean %.3f, mean square %.3f", n, sum[n], squares[n])
		if math.Abs(sum[n]) > 5/math.Sqrt(seeds) || math.Abs(squares[n]-1) > 5*math.Sqrt(2.0/seeds) {
			t.Errorf("turn %d: mean %.3f and mean square %.3f, want 0 and 1", n, sum[n], squares[n])
		}
	}
}

func TestOutput(t *testing.T) {
	var a, b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &a); err != nil {
		t.Fatal(err)
	}
	if err := run(nil, &b); err != nil {
		t.Fatal(err)
	}
	if a.String() != b.String() {
		t.Error("two runs with one seed differ")
	}
	for name, lines := range map[string]int{"shares.csv": 11, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-turned", "2"}, {"-leave", "-0.1"}, {"-leave", "x"}, {"-turns", "0"}, {"-molecules", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
