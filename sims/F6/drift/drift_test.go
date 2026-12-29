package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run. The limit
// is 4 standard errors: with a new seed, a correct program fails one comparison
// about once in 16,000 times.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// The mean share stays in one generation. For 3 copies there are 27 ways to
// draw, and for 4 copies 256. The test makes all of them for each number of
// variants, in whole numbers: over all ways the mean share is the share of now.
func TestMeanShareOverAllDraws(t *testing.T) {
	for _, copies := range []int{3, 4} {
		for variants := range copies + 1 {
			now := firstGeneration(copies, variants)
			ways, total := int(math.Pow(float64(copies), float64(copies))), 0
			for way := range ways {
				for range copies { // the digits of way are the draws
					if now[way%copies].variant {
						total++
					}
					way /= copies
				}
			}
			if total != ways*variants {
				t.Errorf("%d of %d copies: %d variants in %d ways, want %d", variants, copies, total, ways, ways*variants)
			}
		}
	}
}

// A neutral variant is fixed with a chance equal to its share at the start. The
// test runs 10,000 islands for each case. For a share of one half the standard
// error is 0.005, so the result may be off by 0.02.
func TestFixedWithTheShareOfTheStart(t *testing.T) {
	const islands = 10000
	for i, c := range []struct{ copies, variants int }{{10, 1}, {10, 5}, {16, 4}, {20, 15}} {
		e := runIslands(source(uint64(i)), c.copies, c.variants, islands)
		got, want := float64(e.fixed)/islands, float64(c.variants)/float64(c.copies)
		standardError := math.Sqrt(want * (1 - want) / islands)
		t.Logf("%d of %d copies: fixed on %.4f of the islands, want %.4f, limit %.4f", c.variants, c.copies, got, want, limit*standardError)
		if math.Abs(got-want) > limit*standardError {
			t.Errorf("%d of %d copies: fixed on %g of the islands, want %g", c.variants, c.copies, got, want)
		}
		// The mean share stays the same in each generation. Its largest standard
		// error is the one at the end, when each share is 0 or 1.
		for generation, count := range e.variants {
			mean := float64(count) / float64(islands*c.copies)
			if math.Abs(mean-want) > limit*standardError {
				t.Errorf("%d of %d copies, generation %d: mean share %g, want %g", c.variants, c.copies, generation, mean, want)
			}
		}
	}
}

// The reason behind it: each of the 16 copies of the start is the founder of the
// whole island with the same chance. The sum of (found - expected)²/expected has
// the mean 15 and the standard deviation sqrt(30) = 5.5 for 16 founders. A
// correct program is above 45 less than once in 10,000 seeds.
func TestEachFounderHasTheSameChance(t *testing.T) {
	const copies, islands = 16, 10000
	e := runIslands(source(9), copies, 4, islands)
	expected, sum := float64(islands)/copies, 0.0
	for _, wins := range e.wins {
		sum += (float64(wins) - expected) * (float64(wins) - expected) / expected
	}
	t.Logf("the sum is %.1f", sum)
	if sum > 45 {
		t.Errorf("the sum is %.1f, more than 45: %v", sum, e.wins)
	}
}

// exactTime is the exact mean number of generations until one founder is left.
// It looks back: i copies of now have j different parents with a known chance.
// The mean time from i copies is one generation and then the mean time from j.
func exactTime(copies int) float64 {
	m := float64(copies)
	// chance[j] is the chance of j different parents, for i copies.
	chance := make([]float64, copies+1)
	chance[0] = 1
	time := make([]float64, copies+1)
	for i := 1; i <= copies; i++ {
		// One more copy takes a parent that is already there, or a new one.
		for j := i; j >= 1; j-- {
			chance[j] = chance[j]*float64(j)/m + chance[j-1]*(m-float64(j-1))/m
		}
		chance[0] = 0
		if i == 1 {
			continue
		}
		sum := 1.0
		for j := 1; j < i; j++ {
			sum += chance[j] * time[j]
		}
		time[i] = sum / (1 - chance[i]) // chance[i]: nothing happens in this generation
	}
	return time[copies]
}

// For 2 copies the two have the same parent with the chance 1/2, so the mean
// time is 2 generations. For more copies the test compares 10,000 islands with
// the exact time. The standard deviation of the time is below 1.2 times the
// number of copies, so the limit is a little wide.
func TestTimeToOneFounder(t *testing.T) {
	const islands = 10000
	if got := exactTime(2); math.Abs(got-2) > 1e-12 {
		t.Errorf("the exact time for 2 copies is %g, want 2", got)
	}
	for _, copies := range []int{2, 5, 16, 25} {
		e := runIslands(source(uint64(copies)), copies, 1, islands)
		got, want := float64(e.generations)/islands, exactTime(copies)
		error4 := limit * 1.2 * float64(copies) / math.Sqrt(islands)
		t.Logf("%d copies: %.2f generations, want %.2f, limit %.2f", copies, got, want, error4)
		if math.Abs(got-want) > error4 {
			t.Errorf("%d copies: %g generations, want %g", copies, got, want)
		}
	}
}

// No founder that is lost comes back, and the number of copies stays.
func TestLostIsLost(t *testing.T) {
	for seed := range uint64(200) {
		island := runIsland(source(seed), 12, 3)
		alive := make(map[int]bool)
		for i := range 12 {
			alive[i] = true
		}
		for generation, now := range island {
			here := make(map[int]bool)
			for _, c := range now {
				if !alive[c.founder] {
					t.Fatalf("seed %d, generation %d: founder %d came back", seed, generation, c.founder)
				}
				if c.variant != (c.founder < 3) {
					t.Fatalf("seed %d, generation %d: a copy changed its spelling", seed, generation)
				}
				here[c.founder] = true
			}
			if len(now) != 12 {
				t.Fatalf("seed %d, generation %d: %d copies", seed, generation, len(now))
			}
			alive = here
		}
		if len(alive) != 1 {
			t.Errorf("seed %d: %d founders at the end", seed, len(alive))
		}
	}
}

func TestOutput(t *testing.T) {
	var screen strings.Builder
	folders := []string{t.TempDir(), t.TempDir()}
	for _, folder := range folders {
		if err := run([]string{"-islands", "50", "-out", folder}, &screen); err != nil {
			t.Fatal(err)
		}
	}
	for _, name := range []string{"result.txt", "island.csv", "means.csv", "founders.csv", "summary.json"} {
		one, err := os.ReadFile(filepath.Join(folders[0], name))
		if err != nil {
			t.Fatal(err)
		}
		two, err := os.ReadFile(filepath.Join(folders[1], name))
		if err != nil || string(one) != string(two) {
			t.Errorf("%s: two runs with one seed differ, %v", name, err)
		}
	}
	if err := run([]string{"-copies", "60", "-islands", "5"}, &screen); err != nil {
		t.Errorf("60 copies, more than the alphabet has letters: %v", err)
	}
}

func TestBadFlags(t *testing.T) {
	var screen strings.Builder
	for _, args := range [][]string{{"-copies", "1"}, {"-copies", "201"}, {"-variants", "-1"}, {"-variants", "17"}, {"-islands", "0"}} {
		if err := run(args, &screen); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
