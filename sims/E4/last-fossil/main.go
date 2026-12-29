// Command last-fossil puts the finds of a species at random in the time in which
// it lived, and asks how far its last find lies before its true end. It is the
// simulation of E4, Chapter 14.
//
//	go run ./E4/last-fossil -out E4/last-fossil/out
//
// Each species lives for the time L and then ends. It leaves n fossils that
// somebody finds, and each find is equally likely at each moment of that time.
// The gap between the last find and the true end is above 0, and its mean is
// L/(n + 1).
//
// Many species end on the same day. Their last finds do not lie on that day but
// before it, some far and some near, so the species seem to fade out one by one.
// Signor and Lipps described this effect. The program counts how many species
// still have a later find at each time before the end, beside the exact mean
//
//	species x (1 - (1 - d/L)^n)    at the time d before the end
//
// It writes finds.csv (all finds), fade.csv (the species that seem to be there),
// gaps.csv (the mean gap for 1 to 99 finds) and summary.json. With no -out it
// prints the tables only. The numbers are made up.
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
	"sort"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "last-fossil:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("last-fossil", flag.ContinueOnError)
	fs.SetOutput(w)
	species := fs.Int("species", 50, "the number of species that end on the same day")
	finds := fs.Int("finds", 9, "the finds of each species")
	length := fs.Float64("range", 10, "the time for which each species lived, in million years")
	repeats := fs.Int("repeats", 20000, "the species for each row of the table of mean gaps")
	seed := fs.Uint64("seed", 1, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints its tables only")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *species < 1 || *species > 10000:
		return errors.New("-species must be from 1 to 10,000")
	case *finds < 1 || *finds > 10000 || *finds**species > 1000000:
		return errors.New("-finds must be from 1 to 10,000, with at most 1,000,000 finds in all")
	case !(*length >= 0.001 && *length <= 10000):
		return errors.New("-range must be from 0.001 to 10,000 million years")
	case *repeats < 2 || *repeats > 1000000:
		return errors.New("-repeats must be from 2 to 1,000,000")
	}
	n, L := *finds, *length

	world := make([][]float64, *species)
	rng := rand.New(rand.NewPCG(*seed, 1))
	for i := range world {
		world[i] = beforeEnd(rng, n, L)
	}
	sort.Slice(world, func(i, j int) bool { return world[i][0] > world[j][0] })
	gaps := make([]float64, *species)
	for i, list := range world {
		gaps[i] = list[0]
	}
	mean := average(gaps)
	fmt.Fprintf(w, "%s species live for %g million years and all end on the same day. Each one leaves %s finds.\n\n", whole(*species), L, whole(n))
	fmt.Fprintf(w, "%-22s %12s %15s %12s\n", "million years", "species", "species with", "exact")
	fmt.Fprintf(w, "%-22s %12s %15s %12s\n", "before the end", "alive", "a later find", "mean")
	for _, share := range []float64{0.5, 0.4, 0.3, 0.2, 0.15, 0.1, 0.05, 0.02, 0.01, 0} {
		seen := later(gaps, share*L)
		fmt.Fprintf(w, "%-22g %12d %15d %12.1f  %s\n", round(share*L), *species, seen, float64(*species)*seems(n, share), strings.Repeat("#", seen*50 / *species))
	}
	fmt.Fprintf(w, "\nThe mean gap between the last find and the true end is %.2f million years (exact %.2f).\n", mean, meanGap(n, L))
	fmt.Fprintf(w, "The shortest gap is %.2f and the longest %.2f million years.\n", gaps[len(gaps)-1], gaps[0])

	fmt.Fprintf(w, "\nMore finds, shorter gaps (%s species in each row, million years):\n%8s %14s %14s %14s\n", whole(*repeats), "finds", "mean gap", "L/(n+1)", "spread")
	table := [][]string{{"finds", "simulated_mean_gap", "exact_mean_gap", "simulated_spread", "exact_spread"}}
	for i, k := range []int{1, 2, 4, 9, 19, 49, 99} {
		r := rand.New(rand.NewPCG(*seed, uint64(2+i)))
		list := make([]float64, *repeats)
		for j := range list {
			list[j] = gap(r, k, L)
		}
		m, sd := average(list), deviation(list)
		table = append(table, []string{strconv.Itoa(k), num(m), num(meanGap(k, L)), num(sd), num(spread(k, L))})
		fmt.Fprintf(w, "%8d %14.3f %14.3f %14.3f\n", k, m, meanGap(k, L), sd)
	}
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers, times in million years: go run ./E4/last-fossil -species %d -finds %d -range %g -repeats %d -seed %d -out E4/last-fossil/out\n", *species, n, L, *repeats, *seed)
	all := [][]string{{"species", "find", "before_the_end"}}
	for i, list := range world {
		for j, x := range list {
			all = append(all, []string{strconv.Itoa(i + 1), strconv.Itoa(j + 1), num(x)})
		}
	}
	fade := [][]string{{"before_the_end", "species_alive", "species_with_a_later_find", "exact_mean"}}
	for i := 50; i >= 0; i-- {
		share := float64(i) / 50
		fade = append(fade, []string{num(share * L), strconv.Itoa(*species), strconv.Itoa(later(gaps, share*L)), num(float64(*species) * seems(n, share))})
	}
	for name, rows := range map[string][][]string{"finds.csv": all, "fade.csv": fade, "gaps.csv": table} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "seed": *seed, "species": *species, "finds": n, "range": L, "repeats": *repeats,
		"mean_gap": round(mean), "exact_mean_gap": round(meanGap(n, L)), "shortest_gap": round(gaps[len(gaps)-1]), "longest_gap": round(gaps[0]),
		"species_with_a_find_in_the_last_tenth": later(gaps, L/10), "exact_mean_in_the_last_tenth": round(float64(*species) * seems(n, 0.1)),
	})
}

// beforeEnd puts n finds at random in a range of the length L. It gives their
// distances from the true end, the last find first.
func beforeEnd(rng *rand.Rand, n int, L float64) []float64 {
	list := make([]float64, n)
	for i := range list {
		list[i] = L * rng.Float64()
	}
	sort.Float64s(list)
	return list
}

// gap is the distance from the last of n finds to the true end.
func gap(rng *rand.Rand, n int, L float64) float64 {
	least := 1.0
	for range n {
		least = min(least, rng.Float64())
	}
	return least * L
}

// meanGap is the exact mean of the gap.
func meanGap(n int, L float64) float64 { return L / float64(n+1) }

// spread is the exact standard deviation of the gap.
func spread(n int, L float64) float64 {
	return L / float64(n+1) * math.Sqrt(float64(n)/float64(n+2))
}

// seems is the chance that a species has a find in the last part of its range,
// given as a share of the range.
func seems(n int, share float64) float64 { return 1 - math.Pow(1-share, float64(n)) }

// later counts the species with a find less than d before the end.
func later(gaps []float64, d float64) int {
	n := 0
	for _, g := range gaps {
		if g < d {
			n++
		}
	}
	return n
}

func average(list []float64) float64 {
	sum := 0.0
	for _, x := range list {
		sum += x
	}
	return sum / float64(len(list))
}

func deviation(list []float64) float64 {
	m, sum := average(list), 0.0
	for _, x := range list {
		sum += (x - m) * (x - m)
	}
	return math.Sqrt(sum / float64(len(list)-1))
}

// whole writes a whole number with a comma between thousands.
func whole(n int) string {
	s := strconv.Itoa(n)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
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
