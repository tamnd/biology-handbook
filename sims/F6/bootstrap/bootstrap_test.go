package main

import (
	"encoding/csv"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"testing"
)

// The seeds are fixed, so each test gives the same result on each run.
func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// The rule in whole numbers, with no dice and no rounding. For a small sample
// the test writes down all n^n resamples. Let S be the sum of a resample. Then
// the variance of S/n over all resamples is s²/n when
//
//	N·ΣS² - (ΣS)² = N²·(n·Σx² - (Σx)²)/n, with N = n^n resamples.
func TestVarianceOverAllResamples(t *testing.T) {
	for _, sample := range [][]int{{7}, {0, 1}, {3, 3}, {1, 2, 6}, {0, 0, 0, 9}, {2, 3, 5, 7, 11}, {-4, 0, 1, 1, 8, 20}} {
		n := len(sample)
		sums := []int{0} // the sums of all resamples, one draw after the other
		for range n {
			var longer []int
			for _, sum := range sums {
				for _, value := range sample {
					longer = append(longer, sum+value)
				}
			}
			sums = longer
		}
		all, sumS, sumSS := len(sums), 0, 0
		for _, sum := range sums {
			sumS += sum
			sumSS += sum * sum
		}
		sumX, sumXX := 0, 0
		for _, value := range sample {
			sumX += value
			sumXX += value * value
		}
		if sumS != all*sumX { // the mean of all the means is the mean of the sample
			t.Errorf("%v: the mean moved", sample)
		}
		if got, want := n*(all*sumSS-sumS*sumS), all*all*(n*sumXX-sumX*sumX); got != want {
			t.Errorf("%v: %d, want %d", sample, got, want)
		}
	}
}

// The three leaves of Chapter 11: the variance is 14/3, and 14/9 for the mean.
func TestThreeLeaves(t *testing.T) {
	if got := variance([]float64{1, 2, 6}); math.Abs(got-14.0/3) > 1e-12 {
		t.Errorf("the variance is %g, want 14/3", got)
	}
}

// The dice against the rule, for samples of 2, 10 and 60 values and 40,000
// resamples each. The mean may be off by 4 standard errors. The error of a
// variance comes from the fourth powers of the distances, and the test permits
// 4 of these standard errors too.
func TestVarianceOfTheMean(t *testing.T) {
	const rounds = 40000
	ten, err := readValues(strings.Split(tenPenguins, ","))
	if err != nil {
		t.Fatal(err)
	}
	var sixty []float64
	for i := range 60 {
		sixty = append(sixty, float64(i*i)) // a sample that leans to one side
	}
	for i, sample := range [][]float64{{0, 1}, ten, sixty} {
		means := bootstrap(source(uint64(i)), sample, mean, rounds)
		got, want := variance(means), variance(sample)/float64(len(sample))
		centre, fourth := mean(means), 0.0
		for _, value := range means {
			fourth += math.Pow(value-centre, 4) / rounds
		}
		standardError := math.Sqrt((fourth - got*got) / rounds)
		t.Logf("%d values: variance %.5g, want %.5g, standard error %.2g", len(sample), got, want, standardError)
		// For {0, 1} the standard error of a variance is not zero, because the
		// means are 0, 1/2 and 1.
		if math.Abs(got-want) > 4*standardError {
			t.Errorf("%d values: variance %g, want %g with standard error %g", len(sample), got, want, standardError)
		}
		if math.Abs(centre-mean(sample)) > 4*math.Sqrt(want/rounds) {
			t.Errorf("%d values: mean %g, want %g", len(sample), centre, mean(sample))
		}
	}
}

// The bootstrap of the largest value fails: no resample goes above the sample,
// and 1 - 0.9^10 = 65.1 percent of them repeat the largest of ten values.
func TestLargest(t *testing.T) {
	const rounds = 40000
	sample := []float64{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
	same := 0
	for _, value := range bootstrap(source(3), sample, largest, rounds) {
		if value > 10 {
			t.Fatalf("a resample has the value %g", value)
		}
		if value == 10 {
			same++
		}
	}
	want := chanceOfLargest(sample)
	if math.Abs(want-0.6513) > 0.0001 {
		t.Errorf("the exact chance is %g, want 0.6513", want)
	}
	if got := float64(same) / rounds; math.Abs(got-want) > 4*math.Sqrt(want*(1-want)/rounds) {
		t.Errorf("the largest value came in %g of the resamples, want %g", got, want)
	}
}

// The ten masses stand in the table of the penguins, all of them of gentoos.
func TestTenPenguinsAreInTheTable(t *testing.T) {
	file, err := os.Open("../../../data/F6/penguins/extract/penguins-raw.csv")
	if err != nil {
		t.Fatal(err)
	}
	defer file.Close()
	rows, err := csv.NewReader(file).ReadAll()
	if err != nil {
		t.Fatal(err)
	}
	left := make(map[float64]int)
	for _, row := range rows {
		if mass, err := strconv.ParseFloat(row[12], 64); err == nil && strings.HasPrefix(row[2], "Gentoo") {
			left[mass]++
		}
	}
	ten, err := readValues(strings.Split(tenPenguins, ","))
	if err != nil {
		t.Fatal(err)
	}
	for _, mass := range ten {
		left[mass]--
		if left[mass] < 0 {
			t.Errorf("no gentoo is left in the table with %g g", mass)
		}
	}
}

func TestMedianAndMiddle(t *testing.T) {
	values := []float64{5, 1, 4, 2}
	if got := median(values); got != 3 || values[0] != 5 {
		t.Errorf("median %g, want 3, and the values must keep their order: %v", got, values)
	}
	if got := median([]float64{9, 1, 2}); got != 2 {
		t.Errorf("median %g, want 2", got)
	}
	var thousand []float64
	for i := range 1000 {
		thousand = append(thousand, float64(i))
	}
	if low, high := middle95(thousand); low != 25 || high != 974 {
		t.Errorf("from %g to %g, want 25 to 974", low, high)
	}
}

func TestOutput(t *testing.T) {
	var screen strings.Builder
	for _, what := range []string{"mean", "median", "largest"} {
		folders := []string{t.TempDir(), t.TempDir()}
		for _, folder := range folders {
			if err := run([]string{"-what", what, "-rounds", "200", "-out", folder}, &screen); err != nil {
				t.Fatal(err)
			}
		}
		for _, name := range []string{"result.txt", "resamples.csv", "bars.csv", "summary.json"} {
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
}

func TestOwnFile(t *testing.T) {
	var screen strings.Builder
	name := filepath.Join(t.TempDir(), "leaves.txt")
	if err := os.WriteFile(name, []byte("1\n2\n6\n"), 0o644); err != nil {
		t.Fatal(err)
	}
	if err := run([]string{"-file", name}, &screen); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(screen.String(), "3 values, mean 3.0, variance 4.7") {
		t.Errorf("the sample is not on the screen: %s", screen.String())
	}
}

func TestBadFlags(t *testing.T) {
	var screen strings.Builder
	for _, args := range [][]string{{"-values", "1"}, {"-values", "1,two"}, {"-values", "1,NaN"}, {"-values", "1,Inf"},
		{"-what", "sum"}, {"-rounds", "10"}, {"-file", "no-such-file"}} {
		if err := run(args, &screen); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
