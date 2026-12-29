// Command plates makes a dilution series, puts a little of it on plates and
// counts the colonies, again and again. It is the simulation of B1, Chapter 7.
//
//	go run ./B1/plates -out B1/plates/out
//
// The flask holds a harmless laboratory strain, E. coli K-12. One millilitre
// goes into nine millilitres of clean water, one millilitre of that into the
// next nine, and so on. A tenth of a millilitre goes on a plate. Each cell has
// the same chance to be in the part that the pipette takes, whatever the other
// cells do. Each cell on a plate makes one colony.
//
// The program does this for many plates, each with its own dilution series.
// The variance of the counts should be equal to their mean, so a mean of 100
// has a standard deviation of 10.
//
// It writes plates.csv (the first 100 series), counts.csv (how many plates had
// each count), result.txt and summary.json. With no -out it prints the result
// as text.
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
	"strings"
)

const (
	full    = 10.0 // the millilitres in the flask and in each tube
	passed  = 1.0  // the millilitres that go on to the next tube
	onPlate = 0.1  // the millilitres that go on a plate
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "plates:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("plates", flag.ContinueOnError)
	fs.SetOutput(w)
	seed := fs.Uint64("seed", 20270107, "the seed of the random numbers")
	sample := fs.Int64("sample", 100_000_000, "the living cells in a millilitre of the flask")
	tubes := fs.Int("tubes", 5, "the number of the tube to count from; the program also counts from the one before and the one after")
	plates := fs.Int("plates", 10000, "the number of plates from each of the three tubes")
	pipette := fs.Float64("pipette", 0, "the error of each pipette step, as a standard deviation in percent of the volume")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *sample < 1 || *sample > 1e12:
		return errors.New("-sample must be from 1 to 1000000000000")
	case *tubes < 2 || *tubes > 11:
		return errors.New("-tubes must be from 2 to 11")
	case *plates < 100 || *plates > 1_000_000:
		return errors.New("-plates must be from 100 to 1000000")
	case !(*pipette >= 0 && *pipette <= 20):
		return errors.New("-pipette must be from 0 to 20 percent")
	}

	counts := repeat(rand.New(rand.NewPCG(*seed, 1)), *plates, *sample, *tubes, *pipette/100)
	text := report(counts, *sample, *tubes, *pipette)
	if *out == "" {
		_, err := io.WriteString(w, text)
		return err
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./B1/plates -seed %d -sample %d -tubes %d -plates %d -pipette %g -out B1/plates/out\n",
		*seed, *sample, *tubes, *plates, *pipette)
	if err := writeCSV(filepath.Join(*out, "plates.csv"), command, firstSeries(counts, *tubes, 100)); err != nil {
		return err
	}
	if err := writeCSV(filepath.Join(*out, "counts.csv"), command, countTable(counts[1], expected(*sample, *tubes))); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text), 0o644); err != nil {
		return err
	}
	summary := map[string]any{"simulated": true, "seed": *seed, "cells_per_ml": *sample, "plates": *plates, "pipette_error_percent": *pipette}
	for i, xs := range counts {
		s := describe(xs)
		summary[fmt.Sprintf("tube_%d", *tubes-1+i)] = map[string]any{
			"expected_mean": round(expected(*sample, *tubes-1+i)), "mean": round(s.mean), "variance": round(s.variance),
			"variance_over_mean": round(s.ratio()), "standard_deviation": round(math.Sqrt(s.variance)), "least": s.least, "most": s.most,
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), summary)
}

// tube is a flask or a tube, with its living cells and its volume.
type tube struct {
	cells int64
	ml    float64
}

// take moves a volume out of the tube and gives the cells that went with it.
// Each cell goes with the chance volume/ml, whatever the others do.
func (t *tube) take(rng *rand.Rand, ml float64) int64 {
	moved := binomial(rng, t.cells, ml/t.ml)
	t.cells -= moved
	t.ml -= ml
	return moved
}

// pipetted is the volume that a pipette takes when a person asks for ml. The
// error is a standard deviation as a share of the volume. All volumes from
// -1.73 to +1.73 standard deviations are equally likely.
func pipetted(rng *rand.Rand, ml, off float64) float64 {
	if off == 0 {
		return ml
	}
	return ml * (1 + off*math.Sqrt(3)*(2*rng.Float64()-1))
}

// series makes one dilution series and gives the colonies on three plates: one
// from the tube before, one from the chosen tube and one from the tube after.
func series(rng *rand.Rand, sample int64, tubes int, off float64) [3]int64 {
	var colonies [3]int64
	now := tube{sample * full, full}
	for i := 1; i <= tubes+1; i++ {
		now = tube{now.take(rng, pipetted(rng, passed, off)), full}
		if i >= tubes-1 {
			colonies[i-tubes+1] = now.take(rng, pipetted(rng, onPlate, off))
		}
	}
	return colonies
}

// repeat gives the counts of many plates from each of the three tubes.
func repeat(rng *rand.Rand, plates int, sample int64, tubes int, off float64) [3][]int64 {
	var counts [3][]int64
	for range plates {
		for i, n := range series(rng, sample, tubes, off) {
			counts[i] = append(counts[i], n)
		}
	}
	return counts
}

// expected is the mean number of colonies on a plate from this tube.
func expected(sample int64, tube int) float64 {
	return float64(sample) * onPlate / math.Pow10(tube)
}

// expectedVariance is the variance of the counts: the mean m, and with errors
// of the pipette also m^2 ((1 + off^2)^steps - 1), where the steps are the
// tubes and the plate.
func expectedVariance(sample int64, tube int, off float64) float64 {
	m := expected(sample, tube)
	return m + m*m*(math.Pow(1+off*off, float64(tube+1))-1)
}

// binomial is the number of successes in n trials with the chance p. It asks
// where the trial in the middle falls when all trials are put in order, and
// then goes on with one half. So it is exact and fast for billions of cells.
func binomial(rng *rand.Rand, n int64, p float64) int64 {
	var count int64
	for n > 20 {
		if p <= 0 {
			return count
		}
		if p >= 1 {
			return count + n
		}
		middle := n/2 + 1
		a, b := gamma(rng, float64(middle)), gamma(rng, float64(n+1-middle))
		at := a / (a + b)
		if at <= p {
			count += middle
			n -= middle
			p = (p - at) / (1 - at)
		} else {
			n = middle - 1
			p /= at
		}
	}
	for range n {
		if rng.Float64() < p {
			count++
		}
	}
	return count
}

// gamma draws from the gamma distribution with this shape, 1 or more, by the
// method of Marsaglia and Tsang (2000).
func gamma(rng *rand.Rand, shape float64) float64 {
	d := shape - 1.0/3
	c := 1 / math.Sqrt(9*d)
	for {
		x := rng.NormFloat64()
		v := 1 + c*x
		if v <= 0 {
			continue
		}
		v = v * v * v
		if math.Log(1-rng.Float64()) < x*x/2+d-d*v+d*math.Log(v) {
			return d * v
		}
	}
}

type summary struct {
	mean, variance float64
	least, most    int64
}

// ratio is the variance over the mean, or 0 when all plates are empty.
func (s summary) ratio() float64 {
	if s.mean == 0 {
		return 0
	}
	return s.variance / s.mean
}

// describe is the mean, the variance (with n - 1) and the two ends.
func describe(xs []int64) summary {
	s := summary{least: xs[0], most: xs[0]}
	n := float64(len(xs))
	for _, x := range xs {
		s.mean += float64(x) / n
		s.least, s.most = min(s.least, x), max(s.most, x)
	}
	for _, x := range xs {
		d := float64(x) - s.mean
		s.variance += d * d / (n - 1)
	}
	return s
}

func report(counts [3][]int64, sample int64, tubes int, pipette float64) string {
	var t strings.Builder
	fmt.Fprintf(&t, "A flask with %s living cells of E. coli K-12 in 1 mL, simulated.\n", whole(float64(sample)))
	fmt.Fprintf(&t, "Each tube: 1 mL of the one before and clean water up to 10 mL. Each plate: 0.1 mL.\n")
	fmt.Fprintf(&t, "%s plates from each tube, each with its own dilution series. Pipette error: %g percent.\n\n", whole(float64(len(counts[0]))), pipette)
	fmt.Fprintf(&t, "   tube   mean count   variance   variance/mean   standard deviation   root of the mean\n")
	for i, xs := range counts {
		s := describe(xs)
		fmt.Fprintf(&t, "%7s  %11.2f  %9.1f  %14.3f  %19.2f  %17.2f\n", "10^-"+strconv.Itoa(tubes-1+i), s.mean, s.variance, s.ratio(), math.Sqrt(s.variance), math.Sqrt(s.mean))
	}

	fmt.Fprintf(&t, "\nThe first five plates of the tube 10^-%d, and the cells in 1 mL of the flask that each one gives:\n", tubes)
	for _, n := range counts[1][:5] {
		fmt.Fprintf(&t, "%6d colonies  %15s\n", n, whole(float64(n)*math.Pow10(tubes)/onPlate))
	}
	m := expected(sample, tubes)
	low, high := math.Ceil(m-2*math.Sqrt(m)), math.Floor(m+2*math.Sqrt(m))
	fmt.Fprintf(&t, "\nPlates of this tube with %.0f to %.0f colonies: %.1f of 100.\n", max(0, low), high, 100*shareIn(counts[1], low, high))
	t.WriteString(bars(counts[1]))
	return t.String()
}

// shareIn is the share of the counts from one bound to the other.
func shareIn(xs []int64, low, high float64) float64 {
	n := 0
	for _, x := range xs {
		if low <= float64(x) && float64(x) <= high {
			n++
		}
	}
	return float64(n) / float64(len(xs))
}

// bars draws the counts on their side: one sign for each half of a percent of
// the plates. A bar is about half a standard deviation wide.
func bars(xs []int64) string {
	s := describe(xs)
	wide := int64(max(1, math.Round(math.Sqrt(s.variance)/2)))
	var t strings.Builder
	fmt.Fprintf(&t, "\n colonies   plates, one # for every %g\n", float64(len(xs))/200)
	for from := s.least / wide * wide; from <= s.most; from += wide {
		share := shareIn(xs, float64(from), float64(from+wide-1))
		line := fmt.Sprintf("%4d-%-4d   %s", from, from+wide-1, strings.Repeat("#", int(math.Round(200*share))))
		t.WriteString(strings.TrimRight(line, " ") + "\n")
	}
	return t.String()
}

func firstSeries(counts [3][]int64, tubes, n int) [][]string {
	rows := [][]string{{"series"}}
	for i := range counts {
		rows[0] = append(rows[0], fmt.Sprintf("colonies_tube_%d", tubes-1+i))
	}
	for k := range n {
		row := []string{strconv.Itoa(k + 1)}
		for i := range counts {
			row = append(row, strconv.FormatInt(counts[i][k], 10))
		}
		rows = append(rows, row)
	}
	return rows
}

// countTable says how many plates had each count, beside the number that the
// distribution of Poisson gives for this mean.
func countTable(xs []int64, mean float64) [][]string {
	plates := map[int64]int{}
	for _, x := range xs {
		plates[x]++
	}
	s := describe(xs)
	rows := [][]string{{"colonies", "plates", "poisson"}}
	for k := s.least; k <= s.most; k++ {
		rows = append(rows, []string{strconv.FormatInt(k, 10), strconv.Itoa(plates[k]), num(float64(len(xs)) * poisson(k, mean))})
	}
	return rows
}

// poisson is the chance of k when chance rules and the mean is m.
func poisson(k int64, m float64) float64 {
	lg, _ := math.Lgamma(float64(k) + 1)
	return math.Exp(float64(k)*math.Log(m) - m - lg)
}

// whole writes a number with no decimals and with commas.
func whole(x float64) string {
	s := strconv.FormatFloat(math.Round(x), 'f', 0, 64)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
}

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

// round keeps six decimals for summary.json.
func round(x float64) float64 { return math.Round(x*1e6) / 1e6 }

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
