// Command beads counts the beads in a jar without counting them all. It is the
// simulation of L5, Chapter 13.
//
//	go run ./L5/beads -out L5/beads/out
//
// A jar holds N white beads. You take M of them, mark them red, put them back
// and mix. Then you take a second handful of C beads and count the red ones, R.
// The Chapman estimate of N is (M + 1)(C + 1)/(R + 1) - 1. The beads stand for
// animals that hide.
//
// The program takes the second handful many times. It also works out the exact
// chance of each R, the exact mean of the estimate, and the range of N that
// fits with one count R. It writes handfuls.csv, distribution.csv, means.csv,
// ranges.csv and summary.json. With no -out it prints a summary of one line.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "beads:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("beads", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Int("n", 200, "the true number of beads in the jar")
	m := fs.Int("marked", 50, "the number of beads that you mark")
	c := fs.Int("second", 50, "the number of beads in the second handful")
	lost := fs.Float64("lost", 0, "the share of the marks that fall off before the second handful, from 0 to 1")
	runs := fs.Int("runs", 10000, "the number of second handfuls")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a summary of one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *n < 1 || *n > 2000:
		return errors.New("-n must be from 1 to 2000")
	case *m < 0 || *m > *n || *c < 0 || *c > *n:
		return errors.New("-marked and -second must be from 0 to the number of beads")
	case !(*lost >= 0 && *lost <= 1):
		return errors.New("-lost must be from 0 to 1")
	case *runs < 2 || *runs > 1000000:
		return errors.New("-runs must be from 2 to 1000000")
	}

	rng := rand.New(rand.NewPCG(*seed, 1))
	counts := make([]int, min(*m, *c)+1)
	from, to := make([]int, len(counts)), make([]int, len(counts))
	for r := range counts {
		from[r], to[r] = fits(*m, *c, r)
	}
	handfuls := [][]string{{"handful", "red", "estimate", "from", "to"}}
	var sum, squares float64
	inRange := 0
	for i := range *runs {
		r := handful(rng, *n, keep(rng, *m, *lost), *c)
		counts[r]++
		e := chapman(*m, *c, r)
		sum += e
		squares += e * e
		if from[r] <= *n && (to[r] == 0 || *n <= to[r]) {
			inRange++
		}
		if i < 20 {
			handfuls = append(handfuls, []string{strconv.Itoa(i + 1), strconv.Itoa(r), num(e), strconv.Itoa(from[r]), upper(to[r])})
		}
	}
	mean := sum / float64(*runs)
	sd := math.Sqrt((squares/float64(*runs) - mean*mean) * float64(*runs) / float64(*runs-1))
	exact, _ := chapmanMean(*n, *m, *c).Float64()
	if *out == "" {
		fmt.Fprintf(w, "%d beads, %d marked, second handful of %d: %d estimates have the mean %.1f and the standard deviation %.1f; the exact mean with no lost marks is %s\n",
			*n, *m, *c, *runs, mean, sd, num(exact))
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./L5/beads -n %d -marked %d -second %d -lost %g -runs %d -seed %d -out L5/beads/out\n", *n, *m, *c, *lost, *runs, *seed)

	distribution := [][]string{{"red", "estimate", "exact_chance_with_no_lost_marks", "simulated_share"}}
	for r := range counts {
		p, _ := chance(*n, *m, *c, r).Float64()
		if p < 1e-6 && counts[r] == 0 {
			continue
		}
		distribution = append(distribution, []string{strconv.Itoa(r), num(chapman(*m, *c, r)), num(p), num(float64(counts[r]) / float64(*runs))})
	}

	means := [][]string{{"beads", "marked", "second", "marked_and_second_reach_the_beads", "chance_of_no_red", "exact_mean", "below_the_truth_by", "standard_deviation"}}
	for _, x := range [][3]int{{200, 5, 5}, {200, 10, 10}, {200, 20, 20}, {200, 30, 30}, {200, 50, 50}, {200, 99, 100}, {200, 100, 100}, {10, 3, 3}, {10, 4, 5}, {10, 5, 5}, {10, 6, 6}} {
		n, m, c := x[0], x[1], x[2]
		none, _ := chance(n, m, c, 0).Float64()
		e, _ := chapmanMean(n, m, c).Float64()
		short, _ := shortfall(n, m, c).Float64()
		enough := "no"
		if m+c >= n {
			enough = "yes"
		}
		means = append(means, []string{strconv.Itoa(n), strconv.Itoa(m), strconv.Itoa(c), enough, num(none), num(e), num(short), num(spread(n, m, c))})
	}

	ranges := [][]string{{"red", "estimate", "from", "to"}}
	for r := range counts {
		ranges = append(ranges, []string{strconv.Itoa(r), num(chapman(*m, *c, r)), strconv.Itoa(from[r]), upper(to[r])})
	}

	for name, rows := range map[string][][]string{
		"handfuls.csv": handfuls, "distribution.csv": distribution, "means.csv": means, "ranges.csv": ranges,
	} {
		if err := writeCSV(filepath.Join(*out, name), command, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "beads": *n, "marked": *m, "second": *c, "lost": *lost, "runs": *runs, "seed": *seed,
		"mean_estimate": round(mean), "sd_estimate": round(sd),
		"exact_mean_with_no_lost_marks": round(exact), "exact_sd_with_no_lost_marks": round(spread(*n, *m, *c)),
		"share_of_ranges_that_hold_the_truth": round(float64(inRange) / float64(*runs)),
	})
}

// chapman is the estimate from m marked beads, a second handful of c and r red
// beads in it.
func chapman(m, c, r int) float64 { return float64((m+1)*(c+1))/float64(r+1) - 1 }

// keep takes away each mark with the chance lost and gives the marks that stay.
func keep(rng *rand.Rand, m int, lost float64) int {
	if lost == 0 {
		return m
	}
	stay := 0
	for range m {
		if rng.Float64() >= lost {
			stay++
		}
	}
	return stay
}

// handful takes c of n beads, one after the other and none back, and counts the
// red ones. Each bead that is left has the same chance to be the next one.
func handful(rng *rand.Rand, n, red, c int) int {
	r := 0
	for left := n; left > n-c; left-- {
		if rng.IntN(left) < red-r {
			r++
		}
	}
	return r
}

// chance is the exact chance of r red beads: the number of handfuls with r of
// the m red and c - r of the n - m white beads, divided by the number of all
// handfuls. This is the hypergeometric distribution.
func chance(n, m, c, r int) *big.Rat {
	if r < 0 || r > m || c-r < 0 || c-r > n-m {
		return new(big.Rat)
	}
	some := new(big.Int).Mul(choose(m, r), choose(n-m, c-r))
	return new(big.Rat).SetFrac(some, choose(n, c))
}

func choose(n, k int) *big.Int { return new(big.Int).Binomial(int64(n), int64(k)) }

// chapmanMean is the exact mean of the estimate over all second handfuls, as a
// fraction with no rounding.
func chapmanMean(n, m, c int) *big.Rat {
	sum := new(big.Rat)
	for r := 0; r <= min(m, c); r++ {
		e := big.NewRat(int64((m+1)*(c+1)), int64(r+1))
		e.Sub(e, big.NewRat(1, 1))
		sum.Add(sum, e.Mul(e, chance(n, m, c, r)))
	}
	return sum
}

// shortfall is N minus the mean of the estimate, from a formula:
// (N + 1) times the chance that c + 1 beads out of N + 1 miss m + 1 given ones.
// No such handful exists when m + c is at least N, and then it is zero.
func shortfall(n, m, c int) *big.Rat {
	if m+c >= n {
		return new(big.Rat)
	}
	s := new(big.Rat).SetFrac(choose(n-m, c+1), choose(n+1, c+1))
	return s.Mul(s, big.NewRat(int64(n+1), 1))
}

// spread is the exact standard deviation of the estimate.
func spread(n, m, c int) float64 {
	var mean, squares float64
	for r := 0; r <= min(m, c); r++ {
		p, _ := chance(n, m, c, r).Float64()
		e := chapman(m, c, r)
		mean += p * e
		squares += p * e * e
	}
	return math.Sqrt(max(0, squares-mean*mean))
}

// fits gives the smallest and the largest number of beads that fit with r red
// beads. A number does not fit when a count as low as r, or as high as r, has a
// chance below 2.5 percent. So the range holds the truth in at least 95 of 100
// handfuls. With no red bead there is no largest number, and high is 0.
func fits(m, c, r int) (low, high int) {
	const tail = 0.025
	low = max(m+c-r, 1)
	step := func(n int, ok func(int) bool) int { // the first n for which ok is true
		size := 1
		for !ok(n + size) {
			size *= 2
		}
		no := n
		for size > 1 {
			size /= 2
			if !ok(no + size) {
				no += size
			}
		}
		return no + 1
	}
	if few, _ := tails(low, m, c, r); few < tail {
		low = step(low, func(n int) bool { few, _ := tails(n, m, c, r); return few >= tail })
	}
	if r == 0 {
		return low, 0
	}
	return low, step(low, func(n int) bool { _, many := tails(n, m, c, r); return many < tail }) - 1
}

// tails gives the chance of r or fewer red beads and of r or more.
func tails(n, m, c, r int) (few, many float64) {
	for k := max(0, m+c-n); k <= min(m, c); k++ {
		p := math.Exp(logChoose(m, k) + logChoose(n-m, c-k) - logChoose(n, c))
		if k <= r {
			few += p
		}
		if k >= r {
			many += p
		}
	}
	return few, many
}

func logChoose(n, k int) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(k + 1))
	c, _ := math.Lgamma(float64(n - k + 1))
	return a - b - c
}

func upper(high int) string {
	if high == 0 {
		return "no limit"
	}
	return strconv.Itoa(high)
}

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

func writeJSON(path string, v any) error {
	data, err := json.MarshalIndent(v, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, append(data, '\n'), 0o644)
}

func writeCSV(path, comment string, rows [][]string) error {
	f, err := os.Create(path)
	if err != nil {
		return err
	}
	defer f.Close()
	if _, err := f.WriteString(comment); err != nil {
		return err
	}
	if err := csv.NewWriter(f).WriteAll(rows); err != nil {
		return err
	}
	return f.Close()
}
