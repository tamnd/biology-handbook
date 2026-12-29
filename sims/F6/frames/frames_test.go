package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/seq"
)

// The seeds are fixed, so each test gives the same result on each run. The limit
// is 4 standard errors: with a new seed, a correct program fails one comparison
// about once in 16,000 times.
const limit = 4

func TestStopChance(t *testing.T) {
	if got := stopChance(50); got != 3.0/64 {
		t.Errorf("the chance of a stop is %g, want 3/64", got)
	}
	// All 64 chances add up to 1, for each share of G and C.
	for gc := 10; gc <= 90; gc += 10 {
		sum := 0.0
		for _, codon := range seq.Codons() {
			sum += codonChance(codon, gc)
		}
		if math.Abs(sum-1) > 1e-12 {
			t.Errorf("gc %d: the chances add up to %g", gc, sum)
		}
	}
}

// With equal bases the mean number of codons up to and with the first stop is
// 64/3 = 21.33. When a stop has the chance p, the mean is 1/p and the standard
// deviation is sqrt(1 - p)/p. The test makes 40,000 readings for each share of
// G and C; for 50 percent the limit is 0.42 codons.
func TestMeanToTheFirstStop(t *testing.T) {
	const readings = 40000
	for _, gc := range []int{30, 50, 70} {
		dice := rand.New(rand.NewPCG(uint64(gc), 1))
		total := 0
		for range readings {
			total += readToStop(dice, gc)
		}
		p := stopChance(gc)
		got, want, error4 := float64(total)/readings, 1/p, limit*math.Sqrt(1-p)/p/math.Sqrt(readings)
		t.Logf("gc %d: mean %.3f, want %.3f, limit %.3f", gc, got, want, error4)
		if math.Abs(got-want) > error4 {
			t.Errorf("gc %d: mean %g, want %g", gc, got, want)
		}
	}
	if want := 1 / stopChance(50); math.Abs(want-64.0/3) > 1e-12 {
		t.Errorf("the exact mean is %g, want 64/3", want)
	}
}

// The formula for the number of open frames against a count of all cases: each
// of the 64^3 = 262,144 rows of three codons is made and searched once.
func TestAllRowsOfThreeCodons(t *testing.T) {
	codons := seq.Codons()
	for least := 1; least <= 3; least++ {
		count := 0
		for _, one := range codons {
			for _, two := range codons {
				for _, three := range codons {
					count += len(seq.OpenFrames(one+two+three, 0, least))
				}
			}
		}
		got, want := expectedInOneReading(3, least, 50), float64(count)/(64*64*64)
		if math.Abs(got-want) > 1e-12 {
			t.Errorf("%d codons or more: the formula gives %g, the count %g", least, got, want)
		}
	}
}

// The mean number of open frames in 200 random strands of 9,000 letters. The
// standard error comes from the strands.
func TestOpenFramesByChance(t *testing.T) {
	const strands, letters = 200, 9000
	for _, gc := range []int{35, 50, 65} {
		dice := rand.New(rand.NewPCG(uint64(gc), 2))
		sum, squares := make([]float64, len(lengths)), make([]float64, len(lengths))
		for range strands {
			count, err := countFrames(seq.Random(dice, letters, gc))
			if err != nil {
				t.Fatal(err)
			}
			for i, n := range count {
				sum[i] += float64(n)
				squares[i] += float64(n * n)
			}
		}
		for i, least := range lengths[:3] { // longer ones are too rare for this test
			mean := sum[i] / strands
			standardError := math.Sqrt((squares[i]/strands - mean*mean) / strands)
			want := expectedFrames(letters, least, gc)
			t.Logf("gc %d, %d codons: mean %.3f, want %.3f, standard error %.3f", gc, least, mean, want, standardError)
			if math.Abs(mean-want) > limit*standardError {
				t.Errorf("gc %d, %d codons: mean %g, want %g with standard error %g", gc, least, mean, want, standardError)
			}
		}
	}
}

func TestOutput(t *testing.T) {
	var screen strings.Builder
	folders := []string{t.TempDir(), t.TempDir()}
	for _, folder := range folders {
		if err := run([]string{"-strands", "3", "-out", folder}, &screen); err != nil {
			t.Fatal(err)
		}
	}
	for _, name := range []string{"result.txt", "stops.csv", "frames.csv", "summary.json"} {
		one, err := os.ReadFile(filepath.Join(folders[0], name))
		if err != nil {
			t.Fatal(err)
		}
		two, err := os.ReadFile(filepath.Join(folders[1], name))
		if err != nil || string(one) != string(two) {
			t.Errorf("%s: two runs with one seed differ, %v", name, err)
		}
	}
}

func TestBadFlags(t *testing.T) {
	var screen strings.Builder
	for _, args := range [][]string{{"-gc", "0"}, {"-gc", "100"}, {"-readings", "0"}, {"-letters", "4"}, {"-strands", "0"}} {
		if err := run(args, &screen); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
