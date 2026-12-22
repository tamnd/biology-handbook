// Command assort deals n pairs of chromosomes into gametes by independent
// assortment, many times over, and counts how often a gamete repeats. It is
// the simulation of C1, Chapter 14.
//
//	go run ./C1/assort -out C1/assort/out
//
// Independent assortment sends either the mother's or the father's member of
// each pair to the gamete, on its own. So a gamete of n pairs is one of 2^n
// line-ups. With 23 pairs that is over eight million, and 1,000 draws almost
// never repeat. Lower n and repeats grow common near the point where 2^n falls
// to about the number of draws. Switch crossing over on and each chromosome
// becomes a patchwork of its two homologues, which lifts the count of distinct
// gametes far past 2^n, so repeats all but vanish even for a few pairs.
//
// It writes repeats.csv (for 1 to 23 pairs, the count of repeats in a run, with
// crossing over off and on, beside the count expected by chance) and
// summary.json (the 23 pair cell of the text and the point where repeats turn
// common). With no -out it prints a one line summary for the pairs given.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"
)

// positions is the number of places along a chromosome where a crossover may
// fall. It sets how fine the patchwork can be when crossing over is on.
const positions = 64

// sweepMax is the largest number of pairs in repeats.csv. The human cell has
// 23, so the sweep runs from 1 to 23.
const sweepMax = 23

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "assort:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("assort", flag.ContinueOnError)
	fs.SetOutput(w)
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	pairs := fs.Int("pairs", 23, "the number of chromosome pairs in the cell")
	runs := fs.Int("runs", 1000, "the number of gametes to draw")
	cross := fs.Bool("cross", false, "switch crossing over on")
	rate := fs.Float64("rate", 1.5, "the mean number of crossovers on a chromosome when crossing over is on")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a one line summary")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *pairs < 1 || *pairs > 63 {
		return errors.New("-pairs must be from 1 to 63")
	}
	if *runs < 1 {
		return errors.New("-runs must be at least 1")
	}
	if *rate < 0 {
		return errors.New("-rate must not be negative")
	}

	if *out == "" {
		rng := rand.New(rand.NewPCG(*seed, 1))
		repeats := countRepeats(rng, *pairs, *runs, *cross, *rate)
		fmt.Fprintf(w, "pairs=%d runs=%d cross=%v: %d repeats of %d gametes, 2^%d = %d line-ups\n",
			*pairs, *runs, *cross, repeats, *runs, *pairs, pow2(*pairs))
		return nil
	}

	rng := rand.New(rand.NewPCG(*seed, 1))
	rows := [][]string{{"pairs", "two_pow_pairs", "runs", "repeats_no_cross", "repeats_cross", "expected_repeats"}}
	var noCross, withCross [sweepMax + 1]int
	halfRepeat := 0
	for n := 1; n <= sweepMax; n++ {
		no := countRepeats(rng, n, *runs, false, *rate)
		cr := countRepeats(rng, n, *runs, true, *rate)
		noCross[n], withCross[n] = no, cr
		rows = append(rows, []string{strconv.Itoa(n), strconv.FormatUint(pow2(n), 10), strconv.Itoa(*runs),
			strconv.Itoa(no), strconv.Itoa(cr), num(expectedRepeats(n, *runs))})
		if no*2 >= *runs {
			halfRepeat = n
		}
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# go run ./C1/assort -seed %d -runs %d -rate %g -out C1/assort/out\n", *seed, *runs, *rate)
	if err := writeCSV(filepath.Join(*out, "repeats.csv"), command, rows); err != nil {
		return err
	}
	summary, err := json.MarshalIndent(map[string]any{
		"seed": *seed, "runs": *runs, "rate": *rate,
		"two_pow_23":                8388608,
		"pairs_23_repeats_no_cross": noCross[23],
		"pairs_23_repeats_cross":    withCross[23],
		// The largest number of pairs at which half or more of the draws repeat
		// with crossing over off. This sits near the point where 2^n falls to
		// the number of draws, about 9 or 10 pairs for 1,000 draws.
		"most_pairs_where_half_repeat": halfRepeat,
	}, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(*out, "summary.json"), append(summary, '\n'), 0o644)
}

// countRepeats draws runs gametes of n pairs and returns how many of them match
// a gamete drawn earlier in the same run.
func countRepeats(rng *rand.Rand, n, runs int, cross bool, rate float64) int {
	seen := make(map[string]bool, runs)
	repeats := 0
	for i := 0; i < runs; i++ {
		key := gamete(rng, n, cross, rate)
		if seen[key] {
			repeats++
		} else {
			seen[key] = true
		}
	}
	return repeats
}

// gamete deals n pairs into one gamete and returns a key that is equal for two
// gametes exactly when they carry the same chromosomes. Without crossing over a
// whole chromosome comes from one parent, so the key is the n choices of
// member and there are 2^n of them. With crossing over each chromosome is a
// patchwork, built by starting from the chosen member and swapping the rest at
// each crossover point, so far more keys are possible.
func gamete(rng *rand.Rand, n int, cross bool, rate float64) string {
	buf := make([]byte, 0, n*8)
	for c := 0; c < n; c++ {
		var pattern uint64
		if rng.Uint64()&1 == 1 {
			pattern = ^uint64(0) // the whole chromosome starts as the father's member
		}
		if cross {
			for k := poisson(rng, rate); k > 0; k-- {
				at := 1 + rng.IntN(positions-1)   // a crossover point along the chromosome
				pattern ^= ^uint64(0) << uint(at) // swap from this point to the far end
			}
		}
		buf = appendUint64(buf, pattern)
	}
	return string(buf)
}

// poisson returns a draw from the Poisson distribution with the given mean, by
// Knuth's method. It sets how many crossovers fall on one chromosome.
func poisson(rng *rand.Rand, lambda float64) int {
	limit := math.Exp(-lambda)
	k, p := 0, 1.0
	for {
		p *= rng.Float64()
		if p <= limit {
			return k
		}
		k++
	}
}

// expectedRepeats is the count of repeats expected by chance when runs gametes
// are drawn with 2^n equally likely line-ups, with crossing over off.
func expectedRepeats(n, runs int) float64 {
	s := math.Pow(2, float64(n))
	distinct := s * (1 - math.Exp(float64(runs)*math.Log1p(-1/s)))
	return float64(runs) - distinct
}

// pow2 returns 2 to the power n for n from 0 to 63.
func pow2(n int) uint64 { return uint64(1) << uint(n) }

// appendUint64 appends the eight bytes of v to b, least significant first.
func appendUint64(b []byte, v uint64) []byte {
	return append(b, byte(v), byte(v>>8), byte(v>>16), byte(v>>24),
		byte(v>>32), byte(v>>40), byte(v>>48), byte(v>>56))
}

// num writes a number with four significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 4, 64) }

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
