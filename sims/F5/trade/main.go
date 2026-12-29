// Command trade makes counts of small colonies in which cells divide and die at
// random, and then tries to find both rates again from the counts. It is the
// simulation of F5, Chapter 14.
//
//	go run ./F5/trade -out F5/trade/out
//
// Each cell divides at the rate b and dies at the rate d. The program plays each
// division and each death with the method of Gillespie in lib/ssa. The mean of
// many colonies from n0 cells is
//
//	mean = n0 exp((b - d) t)
//
// It holds the difference of the two rates and nothing else. So a pair with more
// divisions and more deaths fits a mean curve as well as the true pair, and the
// fit has a long flat valley. The variance between the colonies is
//
//	variance = n0 (b + d) E (E - 1)/(b - d), with E = exp((b - d) t)
//
// It holds the sum too. With the difference and the sum, both rates are known.
//
// The program fits in two steps. The difference comes from the means by least
// squares. Each mean counts with its standard error. Then the variance of each
// day gives a value of the sum, and the program takes the mean of these values.
// On each day it counts new colonies, so the days are independent.
//
// The numbers are made up and belong to no species. One seed gives one result.
//
// It writes days.csv (the counts of each day and the fit), pairs.csv (three pairs
// of rates with one difference), colonies.csv (the colonies of the last day for
// these pairs), valley.csv (the misfit of many pairs, with and without the
// variance) and summary.json. With no -out it prints one line.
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
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "trade:", err)
		os.Exit(1)
	}
}

// looks is the number of days on which colonies are counted.
const looks = 5

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("trade", flag.ContinueOnError)
	fs.SetOutput(w)
	b := fs.Float64("b", 0.5, "the true rate of division of each cell, for each day")
	d := fs.Float64("d", 0.3, "the true rate of death of each cell, for each day")
	start := fs.Int("start", 10, "the cells of each colony at the start")
	colonies := fs.Int("colonies", 200, "the colonies that are counted on each of the 5 days")
	days := fs.Float64("days", 10, "the last day; the others are at one fifth, two fifths and so on")
	seed := fs.Uint64("seed", 1, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*b >= 0 && *b <= 100) || !(*d >= 0 && *d <= 100) || *b+*d == 0 || !(*days >= 1e-3 && *days <= 1e4) {
		return errors.New("-b and -d must be from 0 to 100, not both 0, and -days from 0.001 to 10,000")
	}
	if *start < 1 || *start > 100000 || *colonies < 10 || *colonies > 1000000 {
		return errors.New("-start must be from 1 to 100,000 and -colonies from 10 to 1,000,000")
	}
	if x := (*b - *d) * *days; x > 12 || x < -3 {
		return errors.New("the difference of the rates times -days must be from -3 to 12: the colonies must stay countable")
	}
	mean, _ := kinetics.BirthsAndDeathsAt(*days, *start, *b, *d)
	if events := math.Max(mean, float64(*start)) * (*b + *d) * *days * float64(*colonies*looks); events > 2e9 {
		return errors.New("this needs more than 2 billion events: take fewer colonies or a shorter time")
	}
	e := experiment{start: *start, days: make([]float64, looks)}
	for i := range e.days {
		e.days[i] = *days * float64(i+1) / looks
	}
	counted := e.count(rand.New(rand.NewPCG(*seed, 1)), *b, *d, *colonies)
	f, err := e.fit(counted)
	if err != nil {
		return err
	}
	if *out == "" {
		fmt.Fprintf(w, "true rates b = %g and d = %g; from the means b - d = %.4f (standard error %.4f), from the variances b + d = %.3f (standard error %.3f), so b = %.3f and d = %.3f\n",
			*b, *d, f.difference, f.errDifference, f.sum, f.errSum, (f.sum+f.difference)/2, (f.sum-f.difference)/2)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./F5/trade -b %g -d %g -start %d -colonies %d -days %g -seed %d -out F5/trade/out\n", *b, *d, *start, *colonies, *days, *seed)
	table := [][]string{{"day", "colonies", "mean", "standard_error", "variance", "fitted_mean", "fitted_variance", "exact_mean", "exact_variance", "sum_from_this_variance"}}
	for i, c := range counted {
		fm, fv := kinetics.BirthsAndDeathsAt(c.day, *start, (f.sum+f.difference)/2, (f.sum-f.difference)/2)
		em, ev := kinetics.BirthsAndDeathsAt(c.day, *start, *b, *d)
		table = append(table, []string{num(c.day), strconv.Itoa(*colonies), num(c.mean), num(c.standardError()), num(c.variance), num(fm), num(fv), num(em), num(ev), num(f.sums[i])})
	}

	// Three pairs with the true difference: with no deaths (or no divisions),
	// the true pair, and one with 0.7 more of each for a day.
	lowest := math.Min(*b, *d)
	pairs := [][2]float64{{*b - lowest, *d - lowest}, {*b, *d}, {*b + 0.7, *d + 0.7}}
	if lowest == 0 {
		pairs[0] = [2]float64{*b + 0.3, *d + 0.3}
	}
	three := [][]string{{"b", "d", "day", "mean", "exact_mean", "spread", "exact_spread", "share_of_colonies_died_out"}}
	last := [][]string{{"b", "d", "cells_on_the_last_day"}}
	spreads := []map[string]float64{}
	for i, p := range pairs {
		all := e.count(rand.New(rand.NewPCG(*seed, uint64(i)+2)), p[0], p[1], *colonies)
		for _, c := range all {
			em, ev := kinetics.BirthsAndDeathsAt(c.day, *start, p[0], p[1])
			three = append(three, []string{num(p[0]), num(p[1]), num(c.day), num(c.mean), num(em), num(math.Sqrt(c.variance)), num(math.Sqrt(ev)), num(c.diedOut())})
		}
		for _, n := range all[looks-1].cells {
			last = append(last, []string{num(p[0]), num(p[1]), strconv.Itoa(int(n))})
		}
		_, ev := kinetics.BirthsAndDeathsAt(*days, *start, p[0], p[1])
		spreads = append(spreads, map[string]float64{"b": round(p[0]), "d": round(p[1]), "misfit_of_the_means": round(e.misfitMeans(counted, p[0]-p[1])), "misfit_with_the_variances": round(e.misfitMeans(counted, p[0]-p[1]) + f.misfitVariances(p[0]+p[1])), "mean_on_the_last_day": round(all[looks-1].mean), "spread_on_the_last_day": round(math.Sqrt(all[looks-1].variance)), "exact_spread_on_the_last_day": round(math.Sqrt(ev))})
	}

	valley := [][]string{{"b", "d", "misfit_of_the_means", "misfit_with_the_variances"}}
	top := 2 * math.Max(*b, *d)
	for i := range 41 {
		for j := range 41 {
			tb, td := top*float64(i)/40, top*float64(j)/40
			m := e.misfitMeans(counted, tb-td)
			valley = append(valley, []string{num(tb), num(td), num(m), num(m + f.misfitVariances(tb+td))})
		}
	}
	for name, rows := range map[string][][]string{"days.csv": table, "pairs.csv": three, "colonies.csv": last, "valley.csv": valley} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "seed": *seed, "colonies_each_day": *colonies, "start": *start, "true_b": *b, "true_d": *d,
		"difference_from_the_means": round(f.difference), "its_standard_error": round(f.errDifference),
		"sum_from_the_variances": round(f.sum), "standard_error_of_the_sum": round(f.errSum),
		"b": round((f.sum + f.difference) / 2), "d": round((f.sum - f.difference) / 2),
		"standard_error_of_each_rate": round(math.Hypot(f.errSum, f.errDifference) / 2), "smallest_misfit_of_the_means": round(e.misfitMeans(counted, f.difference)), "pairs": spreads,
	})
}

// experiment says how many cells each colony has at the start, and on which
// days colonies are counted.
type experiment struct {
	start int
	days  []float64
}

// sample is the count of one day.
type sample struct {
	day, mean, variance float64
	cells               []float64 // in each colony
}

func (s sample) standardError() float64 {
	return math.Sqrt(s.variance / float64(len(s.cells)))
}

func (s sample) diedOut() float64 {
	none := 0.0
	for _, n := range s.cells {
		if n == 0 {
			none++
		}
	}
	return none / float64(len(s.cells))
}

// count grows new colonies for each day and counts them.
func (e experiment) count(rng *rand.Rand, b, d float64, colonies int) []sample {
	reactions := kinetics.BirthsAndDeaths(b, d)
	all := make([]sample, len(e.days))
	for i, day := range e.days {
		cells := make([]float64, colonies)
		for c := range cells {
			cells[c] = float64(kinetics.Watch(rng, []int{e.start}, reactions, []float64{day})[0][0])
		}
		all[i] = newSample(day, cells)
	}
	return all
}

func newSample(day float64, cells []float64) sample {
	s := sample{day: day, cells: cells}
	for _, n := range cells {
		s.mean += n / float64(len(cells))
	}
	for _, n := range cells {
		s.variance += (n - s.mean) * (n - s.mean) / float64(len(cells)-1)
	}
	return s
}

// misfitMeans adds the squares of the distances between the means and the curve
// n0 exp(difference t), each counted in standard errors. It has only the
// difference of the two rates in it.
func (e experiment) misfitMeans(all []sample, difference float64) float64 {
	sum := 0.0
	for _, s := range all {
		z := (s.mean - float64(e.start)*math.Exp(difference*s.day)) / s.standardError()
		sum += z * z
	}
	return sum
}

// result holds the difference and the sum of the two rates.
type result struct {
	difference, errDifference float64
	sum, errSum               float64
	sums                      []float64 // the sum from the variance of each day
}

// misfitVariances is the same for the sums that the variances give.
func (r result) misfitVariances(sum float64) float64 {
	total := 0.0
	for _, s := range r.sums {
		z := (s - sum) / (r.errSum * math.Sqrt(float64(len(r.sums))))
		total += z * z
	}
	return total
}

func (e experiment) fit(all []sample) (result, error) {
	for _, s := range all {
		if !(s.mean > 0 && s.variance > 0) {
			return result{}, errors.New("on one day all colonies are equal: count more colonies or wait longer")
		}
	}
	var r result

	// The difference. Each day gives ln(mean/n0)/t, and the best value lies
	// between the smallest and the largest of them. Outside this interval each
	// distance grows. Look at 1,000 places first and then make the interval
	// around the best one smaller.
	low, high := math.Inf(1), math.Inf(-1)
	for _, s := range all {
		one := math.Log(s.mean/float64(e.start)) / s.day
		low, high = math.Min(low, one), math.Max(high, one)
	}
	best, width := low, (high-low)/1000
	for i := range 1001 {
		if x := low + float64(i)*width; e.misfitMeans(all, x) < e.misfitMeans(all, best) {
			best = x
		}
	}
	for ; width > 1e-13; width /= 2 {
		for _, x := range []float64{best - width, best + width} {
			if e.misfitMeans(all, x) < e.misfitMeans(all, best) {
				best = x
			}
		}
	}
	r.difference = best
	// A small change of the difference moves the curve by its slope n0 t E.
	info := 0.0
	for _, s := range all {
		slope := float64(e.start) * s.day * math.Exp(best*s.day) / s.standardError()
		info += slope * slope
	}
	r.errDifference = 1 / math.Sqrt(info)

	// The sum. The variance is the sum times a factor that the difference
	// fixes. The share by which a variance from n colonies is wrong has the
	// size sqrt((q - 1)/n), with q the fourth moment over the square of the
	// second. It is taken as the same on each day.
	share := 0.0
	for _, s := range all {
		_, factor := kinetics.BirthsAndDeathsAt(s.day, e.start, (1+best)/2, (1-best)/2) // b + d = 1
		r.sums = append(r.sums, s.variance/factor)
		r.sum += s.variance / factor / float64(len(all))
		fourth := 0.0
		for _, n := range s.cells {
			fourth += math.Pow(n-s.mean, 4) / float64(len(s.cells))
		}
		share += (fourth/(s.variance*s.variance) - 1) / float64(len(s.cells)) / float64(len(all))
	}
	r.errSum = r.sum * math.Sqrt(share/float64(len(all)))
	return r, nil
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
