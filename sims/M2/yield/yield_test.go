package main

import (
	"math/big"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

var noLeak = new(big.Rat)

func same(t *testing.T, what string, got, want *big.Rat) {
	t.Helper()
	if got.Cmp(want) != 0 {
		t.Errorf("%s: %s, want %s", what, got.RatString(), want.RatString())
	}
}

// The carriers hold all the electrons of glucose. C6H12O6 + 6 O2 gives 6 CO2 and
// 6 H2O, and each O2 takes 4 electrons, so there are 24. NADH and FADH2 bring two
// each. Of the 6 carbons that become carbon dioxide, 2 leave before the cycle
// and 4 in its two turns.
func TestTheCarriersHoldAllElectrons(t *testing.T) {
	s := total()
	if got := 2 * (s.cytosol + s.nadh + s.fadh2); got != 6*4 {
		t.Errorf("the carriers hold %d electrons, want 24", got)
	}
	if s.atp != 4 || s.cytosol != 2 {
		t.Errorf("%d ATP without protons and %d NADH in the cytosol, want 4 and 2", s.atp, s.cytosol)
	}
}

// The proposition of the chapter: 10, 6 and 4 protons give 2.5 and 1.5 ATP for a
// carrier, and 32 or 30 for one glucose. By hand: 28 ATP come from 112 protons,
// 26 from 104, and 4 need no proton.
func TestThirtyOrThirtyTwo(t *testing.T) {
	n, f := ratio(10, whole(4), noLeak), ratio(6, whole(4), noLeak)
	same(t, "ATP for NADH", n, big.NewRat(5, 2))
	same(t, "ATP for FADH2", f, big.NewRat(3, 2))
	same(t, "electrons enter as NADH", glucose(n, f, false), whole(32))
	same(t, "electrons enter as FADH2", glucose(n, f, true), whole(30))
}

// The old books have 3 and 2, and from them 38 and 36.
func TestTheOldWholeNumbers(t *testing.T) {
	same(t, "electrons enter as NADH", glucose(whole(3), whole(2), false), whole(38))
	same(t, "electrons enter as FADH2", glucose(whole(3), whole(2), true), whole(36))
}

// A ring of 8 needs 8/3 protons for one ATP, the 2.7 of Watt and co-workers
// (2010), and 11/3 with the one for transport. By hand: 112 protons then make
// 336/11 ATP, and 104 make 312/11. A ring of 9 would give the 4 of the count with
// whole numbers.
func TestTheRing(t *testing.T) {
	same(t, "ring of 8, no transport", protonsForATP(8, 0), big.NewRat(8, 3))
	cost := protonsForATP(8, 1)
	same(t, "ring of 8", cost, big.NewRat(11, 3))
	n, f := ratio(10, cost, noLeak), ratio(6, cost, noLeak)
	same(t, "electrons enter as NADH", glucose(n, f, false), big.NewRat(4*11+336, 11))
	same(t, "electrons enter as FADH2", glucose(n, f, true), big.NewRat(4*11+312, 11))
	same(t, "ring of 9", protonsForATP(9, 1), whole(4))
	for ring := int64(8); ring < 17; ring++ {
		small, large := protonsForATP(ring, 1), protonsForATP(ring+1, 1)
		if ratio(10, small, noLeak).Cmp(ratio(10, large, noLeak)) <= 0 {
			t.Errorf("a ring of %d gives no more ATP than one of %d", ring, ring+1)
		}
	}
}

// A leak takes its share from the ATP of the chain and nothing from the 4 ATP
// that need no proton. When all protons leak back, the 4 are left.
func TestTheLeak(t *testing.T) {
	for _, protons := range []*big.Rat{whole(4), protonsForATP(8, 1), protonsForATP(15, 1)} {
		for _, asFADH2 := range []bool{false, true} {
			tight := glucose(ratio(10, protons, noLeak), ratio(6, protons, noLeak), asFADH2)
			chain := new(big.Rat).Sub(tight, whole(4))
			for p := int64(0); p <= 100; p++ {
				leak := big.NewRat(p, 100)
				got := glucose(ratio(10, protons, leak), ratio(6, protons, leak), asFADH2)
				want := new(big.Rat).Add(whole(4), mul(chain, big.NewRat(100-p, 100)))
				same(t, "with a leak", got, want)
			}
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"counts.csv": 5, "leak.csv": 8, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-leak", "1.1"}, {"-leak", "x"}, {"-ring", "0"}, {"-atp", "-4"}, {"-transport", "-1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
