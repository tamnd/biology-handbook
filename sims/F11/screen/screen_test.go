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

func of100(x int64) *big.Rat { return big.NewRat(x, 100) }

func same(t *testing.T, what string, got, want *big.Rat) {
	t.Helper()
	if got.Cmp(want) != 0 {
		t.Errorf("%s: %s, want %s", what, got.RatString(), want.RatString())
	}
}

// Of 100,000 people 1,000 are affected. The test finds 900 of them and alarms
// 4,950 of the 99,000 others. So 900 of 5,850 positives are true, exactly 2/13.
func TestTwoOfThirteen(t *testing.T) {
	p, s, c := of100(1), of100(90), of100(95)
	for i, want := range []int64{900, 4950, 100, 94050} {
		same(t, "expected count", expected(100000, p, s, c, 1)[i], big.NewRat(want, 1))
	}
	same(t, "one test", trueShare(p, s, c, 1), big.NewRat(2, 13))
}

// A second independent test leaves 810 true and 247.5 false positives of
// 100,000 people. The share is 36/47, but 190 affected people are now missed.
func TestSecondTest(t *testing.T) {
	p, s, c := of100(1), of100(90), of100(95)
	want := expected(100000, p, s, c, 2)
	same(t, "true positives", want[truePositive], big.NewRat(810, 1))
	same(t, "false positives", want[falsePositive], big.NewRat(495, 2))
	same(t, "missed", want[missed], big.NewRat(190, 1))
	same(t, "two tests", trueShare(p, s, c, 2), big.NewRat(36, 47))
	// The second test is the first one, given to a group with 2/13 affected.
	same(t, "one test after the other", trueShare(big.NewRat(2, 13), s, c, 1), big.NewRat(36, 47))
}

// The share rises with p at each step of 1/1000, for sensitivity above 0 and
// specificity below 1. It needs both: a test that never alarms anybody for
// nothing has the share 1 for each p.
func TestTheShareRises(t *testing.T) {
	steps := 0
	for _, s := range []int64{1, 90, 100} {
		for _, c := range []int64{0, 50, 95, 99} {
			for tests := 1; tests <= 2; tests++ {
				before := new(big.Rat)
				for i := int64(1); i <= 1000; i++ {
					share := trueShare(big.NewRat(i, 1000), of100(s), of100(c), tests)
					if share.Cmp(before) <= 0 {
						t.Fatalf("sensitivity %d, specificity %d: the share does not rise at p = %d/1000", s, c, i)
					}
					before = share
					steps++
				}
				same(t, "everybody is affected", before, one())
			}
		}
	}
	t.Logf("%d steps", steps)
	for i := int64(1); i <= 1000; i++ {
		same(t, "specificity 100", trueShare(big.NewRat(i, 1000), of100(90), one(), 1), one())
	}
}

// A test that finds 5 of 100 affected people and alarms 5 of 100 others knows
// nothing. Among its positives the affected people are as common as before.
func TestUselessTest(t *testing.T) {
	for i := int64(1); i < 100; i++ {
		same(t, "a useless test", trueShare(of100(i), of100(5), of100(95), 1), of100(i))
	}
}

// Each of the four counts of 20 runs with 100,000 people may be off by 4
// standard errors, with one test and with two. With new seeds, a correct
// program would fail one of the 160 comparisons about once in 100 times.
func TestDraws(t *testing.T) {
	const people = 100000
	p, s, c := of100(1), of100(90), of100(95)
	most := 0.0
	for tests := 1; tests <= 2; tests++ {
		want := expected(people, p, s, c, tests)
		for seed := range uint64(20) {
			got := draw(source(seed), people, p, s, c, tests)
			if got[0]+got[1]+got[2]+got[3] != people {
				t.Fatalf("the four counts are not %d people together", people)
			}
			for i := range got {
				e, _ := want[i].Float64()
				off := math.Abs(float64(got[i])-e) / math.Sqrt(e*(1-e/people))
				most = max(most, off)
				if off > 4 {
					t.Errorf("seed %d, %d tests: count %d is %d, want %.1f, off by %.1f standard errors", seed, tests, i, got[i], e, off)
				}
			}
		}
	}
	t.Logf("the largest distance is %.2f standard errors", most)
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dirs := []string{t.TempDir(), t.TempDir()}
	for _, dir := range dirs {
		if err := run([]string{"-out", dir}, &b); err != nil {
			t.Fatal(err)
		}
	}
	for name, lines := range map[string]int{"counts.csv": 6, "table.csv": 6, "result.txt": 0, "summary.json": 0} {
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
	// One person, and nobody positive: the program must not divide by zero.
	if err := run([]string{"-people", "1", "-specificity", "100"}, &b); err != nil {
		t.Error(err)
	}
	for _, args := range [][]string{{"-people", "0"}, {"-affected", "0"}, {"-affected", "100"}, {"-affected", "0.00001"}, {"-affected", "x"}, {"-sensitivity", "0"}, {"-specificity", "101"}, {"-specificity", "-1"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
