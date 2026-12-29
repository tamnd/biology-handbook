// Command birthdeath counts the copies of one molecule in many cells that are
// all alike. It is the simulation of F5, Chapter 12.
//
//	go run ./F5/birthdeath -out F5/birthdeath/out
//
// In each cell a molecule is made at the constant rate k, and each molecule is
// lost at the rate g. The mean number n then follows dn/dt = k - g n and comes
// to rest at k/g. The program does not use this equation. It plays each making
// and each loss as one event, at a time that chance decides, with the method of
// Gillespie in lib/ssa. The cells have the same rates and the same start, and
// their numbers still differ. At rest the numbers have a Poisson distribution,
// so the mean and the variance are both k/g.
//
// The numbers are made up and belong to no gene. Times are in minutes. One seed
// gives one result.
//
// It writes events.csv (the first events of one cell), paths.csv (20 cells in
// time, beside the exact mean), moments.csv (the mean and the variance of all
// cells in time), counts.csv (how many cells have n molecules at the end) and
// summary.json. With no -out it prints one line.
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

	"github.com/tamnd/biology-handbook/sims/lib/kinetics"
	"github.com/tamnd/biology-handbook/sims/lib/ssa"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "birthdeath:", err)
		os.Exit(1)
	}
}

const (
	points     = 100 // the times at which the program looks at the cells, after the start
	pathCells  = 20  // the cells in paths.csv
	listEvents = 20  // the events in events.csv
)

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("birthdeath", flag.ContinueOnError)
	fs.SetOutput(w)
	k := fs.Float64("k", 1, "the molecules made in a cell in each minute")
	g := fs.Float64("g", 0.1, "the rate at which each molecule is lost, for each minute")
	start := fs.Int("start", 0, "the molecules in each cell at the start")
	cells := fs.Int("cells", 10000, "the number of cells")
	minutes := fs.Float64("minutes", 100, "the time to follow")
	seed := fs.Uint64("seed", 1, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	for _, x := range []float64{*k, *g, *minutes} {
		if !(x >= 1e-6 && x <= 1e6) {
			return errors.New("-k, -g and -minutes must be from 1e-6 to 1e6")
		}
	}
	if *start < 0 || *start > 1000000 || *cells < pathCells || *cells > 1000000 {
		return fmt.Errorf("-start must be from 0 to 1,000,000 and -cells from %d to 1,000,000", pathCells)
	}
	if events := float64(*cells) * (2**k**minutes + float64(*start)); events > 1e9 {
		return errors.New("this needs more than a billion events: take fewer cells or a shorter time")
	}

	times := make([]float64, points+1)
	for i := range times {
		times[i] = *minutes * float64(i) / points
	}
	rng := rand.New(rand.NewPCG(*seed, 1))
	numbers := cellsInTime(rng, *k, *g, *start, *cells, times)
	mean, variance := moments(numbers[points])
	exact, exactVariance := theory(*k, *g, *start, *minutes)
	if *out == "" {
		fmt.Fprintf(w, "%d cells after %g minutes: mean %.4g (exact %.4g), variance %.4g (exact %.4g); at rest both are k/g = %.4g\n", *cells, *minutes, mean, exact, variance, exactVariance, *k / *g)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./F5/birthdeath -k %g -g %g -start %d -cells %d -minutes %g -seed %d -out F5/birthdeath/out\n", *k, *g, *start, *cells, *minutes, *seed)

	paths, inTime := [][]string{{"minutes", "exact_mean"}}, [][]string{{"minutes", "mean", "exact_mean", "variance", "exact_variance"}}
	for c := range pathCells {
		paths[0] = append(paths[0], fmt.Sprintf("cell_%d", c+1))
	}
	for i, t := range times {
		m, v := moments(numbers[i])
		em, ev := theory(*k, *g, *start, t)
		inTime = append(inTime, []string{num(t), num(m), num(em), num(v), num(ev)})
		row := []string{num(t), num(em)}
		for c := range pathCells {
			row = append(row, strconv.Itoa(numbers[i][c]))
		}
		paths = append(paths, row)
	}

	count, largest := map[int]int{}, 0
	for _, n := range numbers[points] {
		count[n]++
		largest = max(largest, n)
	}
	counts := [][]string{{"molecules", "cells", "cells_expected_by_poisson"}}
	for n := range largest + 1 {
		counts = append(counts, []string{strconv.Itoa(n), strconv.Itoa(count[n]), num(float64(*cells) * poisson(n, *k / *g))})
	}
	for name, rows := range map[string][][]string{"events.csv": oneCell(rand.New(rand.NewPCG(*seed, 2)), *k, *g, *start, *minutes), "paths.csv": paths, "moments.csv": inTime, "counts.csv": counts} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	low, high := numbers[points][0], numbers[points][0]
	for _, n := range numbers[points] {
		low, high = min(low, n), max(high, n)
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "seed": *seed, "cells": *cells, "minutes": *minutes, "k": *k, "g": *g, "k_over_g": round(*k / *g),
		"mean": round(mean), "variance": round(variance), "spread_over_mean": round(math.Sqrt(variance) / mean),
		"standard_error_of_the_mean": round(math.Sqrt(variance / float64(*cells))), "fewest_molecules": low, "most_molecules": high,
	})
}

// cellsInTime follows each cell and gives the numbers of all cells at each of
// the times.
func cellsInTime(rng *rand.Rand, k, g float64, start, cells int, times []float64) [][]int {
	numbers := make([][]int, len(times))
	for i := range numbers {
		numbers[i] = make([]int, cells)
	}
	reactions := kinetics.MakeAndLose(k, g)
	for c := range cells {
		for i, n := range kinetics.Watch(rng, []int{start}, reactions, times) {
			numbers[i][c] = n[0]
		}
	}
	return numbers
}

// oneCell lists the first events of a cell of its own: the two rates, the
// waiting time, and what happens. It is the table that a person fills by hand.
func oneCell(rng *rand.Rand, k, g float64, start int, minutes float64) [][]string {
	rows := [][]string{{"event", "minutes", "waited", "what", "molecules_before", "molecules_after", "rate_of_making", "rate_of_loss"}}
	last, before := 0.0, -1
	ssa.Run(rng, []int{start}, kinetics.MakeAndLose(k, g), minutes, func(t float64, n []int) {
		if before >= 0 && len(rows) <= listEvents {
			what := "made"
			if n[0] < before {
				what = "lost"
			}
			rows = append(rows, []string{strconv.Itoa(len(rows)), num(t), num(t - last), what, strconv.Itoa(before), strconv.Itoa(n[0]), num(k), num(g * float64(before))})
		}
		last, before = t, n[0]
	})
	return rows
}

// theory is the exact mean and variance at the time t. Each molecule of the
// start is still there with the chance q = exp(-g t), and gives q to the mean
// and q (1 - q) to the variance. The molecules made since then have a Poisson
// distribution with the mean k/g (1 - q).
func theory(k, g float64, start int, t float64) (mean, variance float64) {
	q := math.Exp(-g * t)
	made := -k / g * math.Expm1(-g*t)
	return float64(start)*q + made, float64(start)*q*(1-q) + made
}

// poisson is the chance of n molecules when the mean is m. The logarithm keeps
// large numbers in range.
func poisson(n int, m float64) float64 {
	factorial, _ := math.Lgamma(float64(n) + 1)
	return math.Exp(float64(n)*math.Log(m) - m - factorial)
}

// moments gives the mean, and the variance with the divisor cells - 1.
func moments(numbers []int) (mean, variance float64) {
	for _, n := range numbers {
		mean += float64(n)
	}
	mean /= float64(len(numbers))
	for _, n := range numbers {
		variance += (float64(n) - mean) * (float64(n) - mean)
	}
	return mean, variance / float64(len(numbers)-1)
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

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
