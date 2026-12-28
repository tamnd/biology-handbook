// Command luria-delbruck grows many cultures of bacteria and counts the cells
// that resist a phage, under two rival models. It is the simulation of E1,
// Chapter 4, after the experiment of Luria and Delbrück (1943).
//
//	go run ./E1/luria-delbruck -out E1/luria-delbruck/out
//
// Growth model: a mutation can happen at each division, before any phage is
// there. A mutant passes the resistance to all its descendants. So an early
// mutation gives a large family of resistant cells, and a late one gives a
// small family.
//
// Contact model: no cell resists before the phage arrives. Then each cell of
// the full culture becomes resistant with the same small chance, caused by the
// phage. The program sets this chance from the mean number of resistant cells
// that the grown cultures show, as a person with real cultures must do. So the
// two models agree on the mean, and only the spread can decide between them.
//
// It writes cultures.csv (the resistant cells in 100 cultures of each model),
// distribution.csv (the share of all cultures by the number of resistant
// cells) and summary.json (the share with none, the mean and the variance over
// the mean). With no -out it prints a summary of one line.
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
		fmt.Fprintln(os.Stderr, "luria-delbruck:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("luria-delbruck", flag.ContinueOnError)
	fs.SetOutput(w)
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	m := fs.Float64("m", 1, "the mean number of mutations in a culture")
	doublings := fs.Int("doublings", 27, "the number of doublings from one cell to the full culture")
	cultures := fs.Int("cultures", 20000, "the number of cultures of each model")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a summary of one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *doublings < 1 || *doublings > 40 {
		return errors.New("-doublings must be from 1 to 40")
	}
	if !(*m > 0) || *m > divisions(*doublings)/10 {
		return errors.New("-m must be above 0 and at most one tenth of the number of divisions")
	}
	if *cultures < 100 || *cultures > 10_000_000 {
		return errors.New("-cultures must be from 100 to 10000000")
	}

	mu := *m / divisions(*doublings)
	cells := int64(1) << *doublings
	grown := sample(rand.New(rand.NewPCG(*seed, 1)), *cultures,
		func(rng *rand.Rand) int64 { return growth(rng, *doublings, mu) })
	a := describe(grown)
	contacted := contact(rand.New(rand.NewPCG(*seed, 2)), *cultures, cells, a.mean)
	b := describe(contacted)

	if *out == "" {
		fmt.Fprintf(w, "m=%g cells=%d cultures=%d: growth: none in %s, variance/mean %s; contact: none in %s, variance/mean %s; e^-m = %s\n",
			*m, cells, *cultures, num(a.none), num(a.ratio()), num(b.none), num(b.ratio()), num(math.Exp(-*m)))
		return nil
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./E1/luria-delbruck -seed %d -m %g -doublings %d -cultures %d -out E1/luria-delbruck/out\n",
		*seed, *m, *doublings, *cultures)
	// One experiment of 100 cultures has its own mean, so its rival does too.
	few := grown[:100]
	fewContacted := contact(rand.New(rand.NewPCG(*seed, 3)), len(few), cells, describe(few).mean)
	rows := [][]string{{"culture", "growth_resistant", "contact_resistant"}}
	for i := range few {
		rows = append(rows, []string{strconv.Itoa(i + 1), strconv.FormatInt(few[i], 10), strconv.FormatInt(fewContacted[i], 10)})
	}
	if err := writeCSV(filepath.Join(*out, "cultures.csv"), command, rows); err != nil {
		return err
	}

	rows = [][]string{{"from", "to", "growth_share", "contact_share"}}
	for from, to := int64(0), int64(0); from <= max(a.most, b.most); from, to = to+1, 2*to+1 {
		rows = append(rows, []string{strconv.FormatInt(from, 10), strconv.FormatInt(to, 10),
			num(shareIn(grown, from, to)), num(shareIn(contacted, from, to))})
	}
	if err := writeCSV(filepath.Join(*out, "distribution.csv"), command, rows); err != nil {
		return err
	}

	report := func(xs []int64) map[string]any {
		s := describe(xs)
		return map[string]any{"share_with_none": s.none, "mean": s.mean, "variance": s.variance,
			"variance_over_mean": s.ratio(), "most": s.most}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "seed": *seed, "m": *m, "cells": cells, "cultures": *cultures,
		"mutation_chance_per_division": mu,
		"exp_minus_m":                  math.Exp(-*m),
		"growth_exact_mean":            growthMean(*doublings, mu),
		"growth":                       report(grown),
		"contact":                      report(contacted),
		"growth_100_cultures":          report(few),
		"contact_100_cultures":         report(fewContacted),
	})
}

// contact is the number of resistant cells in each of the cultures when every
// cell becomes resistant with the same chance, for a given mean number.
func contact(rng *rand.Rand, cultures int, cells int64, mean float64) []int64 {
	return sample(rng, cultures, func(rng *rand.Rand) int64 { return binomial(rng, cells, mean/float64(cells)) })
}

// divisions is the number of divisions from one cell to 2^doublings cells.
func divisions(doublings int) float64 { return math.Exp2(float64(doublings)) - 1 }

// growth is the number of resistant cells in one culture that starts from one
// sensitive cell. In each doubling every cell divides. A division of a
// sensitive cell gives one resistant and one sensitive cell with the chance mu,
// and two sensitive cells if not.
func growth(rng *rand.Rand, doublings int, mu float64) int64 {
	sensitive, resistant := int64(1), int64(0)
	for range doublings {
		mutations := binomial(rng, sensitive, mu)
		sensitive = 2*sensitive - mutations
		resistant = 2*resistant + mutations
	}
	return resistant
}

// growthMean is the exact mean of growth: the mean number of sensitive cells is
// multiplied by 2 - mu in each doubling, and the other cells resist.
func growthMean(doublings int, mu float64) float64 {
	g := float64(doublings)
	return -math.Exp2(g) * math.Expm1(g*math.Log1p(-mu/2))
}

// growthVariance is the exact variance of growth.
func growthVariance(doublings int, mu float64) float64 {
	mean, variance := 1.0, 0.0 // of the sensitive cells
	for range doublings {
		variance = (2-mu)*(2-mu)*variance + mu*(1-mu)*mean
		mean *= 2 - mu
	}
	return variance
}

// binomial is the number of successes in n trials with the chance p, which must
// be below 1. It draws the gap from one success to the next, so it is exact and
// its time depends on the number of successes and not on n.
func binomial(rng *rand.Rand, n int64, p float64) int64 {
	if p <= 0 {
		return 0
	}
	var count int64
	left := float64(n)
	for {
		// 1 - Float64 is above 0, so the logarithm is finite.
		left -= math.Floor(math.Log(1-rng.Float64())/math.Log1p(-p)) + 1
		if left < 0 {
			return count
		}
		count++
	}
}

func sample(rng *rand.Rand, n int, draw func(*rand.Rand) int64) []int64 {
	xs := make([]int64, n)
	for i := range xs {
		xs[i] = draw(rng)
	}
	return xs
}

type summary struct {
	none, mean, variance float64
	most                 int64
}

// ratio is the variance over the mean, or 0 when no culture has a resistant
// cell.
func (s summary) ratio() float64 {
	if s.mean == 0 {
		return 0
	}
	return s.variance / s.mean
}

// describe is the share of the cultures with no resistant cell, the mean, the
// variance (with n - 1) and the largest number.
func describe(xs []int64) summary {
	var s summary
	n := float64(len(xs))
	s.none = shareIn(xs, 0, 0)
	for _, x := range xs {
		s.mean += float64(x) / n
		s.most = max(s.most, x)
	}
	for _, x := range xs {
		d := float64(x) - s.mean
		s.variance += d * d / (n - 1)
	}
	return s
}

// shareIn is the share of the numbers from one bound to the other.
func shareIn(xs []int64, from, to int64) float64 {
	count := 0
	for _, x := range xs {
		if from <= x && x <= to {
			count++
		}
	}
	return float64(count) / float64(len(xs))
}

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
