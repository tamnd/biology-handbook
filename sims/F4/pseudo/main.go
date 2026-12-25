// Command pseudo shows how repeated looks at one animal understate the spread
// of a mean. It is the simulation of F4, Chapter 4.
//
//	go run ./F4/pseudo -out F4/pseudo/out
//
// It builds animals that each give m cells. The cells of one animal share a
// common offset, so two cells from the same animal are alike with a chosen
// correlation r. A single cell has variance one, so r is the share of that
// variance that the animal offset carries.
//
// The mean of m cells from one animal has variance (1 + (m-1)r)/m, not the 1/m
// that m independent looks would give. The ratio of the two, the factor
// 1 + (m-1)r, is the price of counting looks as units. The program measures the
// variance of the animal mean over many animals and checks it against the
// factor. For r above 0 and m past a handful, the measured variance sits far
// above the naive 1/m, so a test fed the naive spread reports a confidence the
// data has not earned.
//
// It writes factor.csv (for a sweep of m and r, the naive variance 1/m, the
// predicted variance, the measured variance, and the predicted and measured
// factors) and summary.json (the m = 100, r = 0.1 cell of the text, where the
// factor is 10.9). With no -out it prints a one line summary for the m and r
// given.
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

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "pseudo:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("pseudo", flag.ContinueOnError)
	fs.SetOutput(w)
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	cells := fs.Int("cells", 100, "the number of cells measured from each animal")
	corr := fs.Float64("r", 0.1, "the correlation between two cells of one animal, from 0 to 1")
	animals := fs.Int("animals", 200000, "the number of animals drawn to measure the spread")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a one line summary")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *cells < 1 {
		return errors.New("-cells must be at least 1")
	}
	if *corr < 0 || *corr > 1 {
		return errors.New("-r must be from 0 to 1")
	}
	if *animals < 1 {
		return errors.New("-animals must be at least 1")
	}

	if *out == "" {
		rng := rand.New(rand.NewPCG(*seed, 1))
		measured := measureVariance(rng, *cells, *corr, *animals)
		fmt.Fprintf(w, "cells=%d r=%g: measured factor %s, predicted %s\n",
			*cells, *corr, num(measured*float64(*cells)), num(factor(*cells, *corr)))
		return nil
	}

	mValues := []int{1, 2, 3, 5, 10, 20, 50, 100, 200}
	rValues := []float64{0, 0.05, 0.1, 0.2, 0.5}
	rng := rand.New(rand.NewPCG(*seed, 1))
	rows := [][]string{{"cells", "r", "naive_var", "predicted_var", "measured_var", "predicted_factor", "measured_factor"}}
	for _, r := range rValues {
		for _, m := range mValues {
			naive := 1 / float64(m)
			predicted := factor(m, r) * naive
			measured := measureVariance(rng, m, r, *animals)
			rows = append(rows, []string{
				strconv.Itoa(m), num(r), num(naive), num(predicted), num(measured),
				num(factor(m, r)), num(measured * float64(m)),
			})
		}
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# go run ./F4/pseudo -seed %d -animals %d -out F4/pseudo/out\n", *seed, *animals)
	if err := writeCSV(filepath.Join(*out, "factor.csv"), command, rows); err != nil {
		return err
	}
	summary, err := json.MarshalIndent(map[string]any{
		"seed":             *seed,
		"animals":          *animals,
		"cells":            100,
		"r":                0.1,
		"predicted_factor": factor(100, 0.1),
		"measured_factor":  measureVariance(rng, 100, 0.1, *animals) * 100,
	}, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(*out, "summary.json"), append(summary, '\n'), 0o644)
}

// factor returns 1 + (m-1)r, the amount by which the variance of the mean of m
// cells from one animal exceeds the 1/m of m independent looks.
func factor(m int, r float64) float64 { return 1 + float64(m-1)*r }

// measureVariance draws the given number of animals, takes the mean of m cells
// from each, and returns the variance of that mean across animals. Each cell is
// sqrt(r) times a shared animal offset plus sqrt(1-r) times its own noise, both
// standard normal, so a single cell has variance one and two cells of one
// animal have correlation r. The mean over animals is zero by construction, so
// the variance is the mean of the squared animal means.
func measureVariance(rng *rand.Rand, m int, r float64, animals int) float64 {
	a := math.Sqrt(r)
	e := math.Sqrt(1 - r)
	sum := 0.0
	for i := 0; i < animals; i++ {
		offset := rng.NormFloat64()
		noise := 0.0
		for c := 0; c < m; c++ {
			noise += rng.NormFloat64()
		}
		mean := a*offset + e*noise/float64(m)
		sum += mean * mean
	}
	return sum / float64(animals)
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
