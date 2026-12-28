// Command drift-beads draws each generation of a population at random from the
// last one, as beads from a bag with replacement. It is the simulation of E1,
// Chapter 7.
//
//	go run ./E1/drift-beads -out E1/drift-beads/out
//
// A bag holds n beads, the n copies of a gene. Some are red: they are the
// neutral variant. To make the next bag, draw a bead, note its colour, put it
// back, and repeat this n times. No colour has an advantage, but the share of
// red moves by chance until all beads are red (fixed) or none is (lost). The
// draws come from the package lib/wf, with no selection.
//
// It writes paths.csv (the share in each generation, for some small and some
// large populations), variety.csv (the mean chance that two copies differ,
// beside the exact value) and summary.json (the share of the runs in which the
// variant was fixed). With no -out it prints a summary of one line.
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

	"github.com/tamnd/biology-handbook/sims/lib/wf"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "drift-beads:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("drift-beads", flag.ContinueOnError)
	fs.SetOutput(w)
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	small := fs.Int("small", 20, "the number of copies in the small population")
	large := fs.Int("large", 1000, "the number of copies in the large population")
	start := fs.Float64("start", 0.2, "the share of the variant at the start")
	paths := fs.Int("paths", 20, "the number of paths for each population")
	generations := fs.Int("generations", 100, "the number of generations in a path")
	runs := fs.Int("runs", 10000, "the number of runs behind the share that is fixed and the mean variety")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a summary of one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *small < 2 || *large < 2 {
		return errors.New("-small and -large must be at least 2")
	}
	if !(*start >= 0 && *start <= 1) {
		return errors.New("-start must be from 0 to 1")
	}
	if *paths < 1 || *generations < 1 || *runs < 2 {
		return errors.New("-paths and -generations must be at least 1, and -runs at least 2")
	}
	first := func(n int) int { return int(math.Round(*start * float64(n))) }

	// Each result has a stream of its own, so a change of one flag does not
	// change the other results.
	fixed := fixedShare(rand.New(rand.NewPCG(*seed, 1)), *small, first(*small), *runs)
	if *out == "" {
		fmt.Fprintf(w, "copies=%d start=%d runs=%d: fixed in %s of the runs, expected %s\n", *small, first(*small),
			*runs, num(fixed), num(float64(first(*small))/float64(*small)))
		return nil
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./E1/drift-beads -seed %d -small %d -large %d -start %g -paths %d -generations %d -runs %d -out E1/drift-beads/out\n",
		*seed, *small, *large, *start, *paths, *generations, *runs)

	head := []string{"generation"}
	rows := make([][]string, *generations+1)
	for g := range rows {
		rows[g] = []string{strconv.Itoa(g)}
	}
	rng := rand.New(rand.NewPCG(*seed, 2))
	ended := map[string]int{}
	for _, pop := range []struct {
		name string
		n    int
	}{{"small", *small}, {"large", *large}} {
		for i := range *paths {
			head = append(head, fmt.Sprintf("%s_%d", pop.name, i+1))
			p := path(rng, pop.n, first(pop.n), *generations)
			for g, k := range p {
				rows[g] = append(rows[g], num(float64(k)/float64(pop.n)))
			}
			switch p[*generations] {
			case 0:
				ended[pop.name+"_lost"]++
			case pop.n:
				ended[pop.name+"_fixed"]++
			default:
				ended[pop.name+"_both_left"]++
			}
		}
	}
	if err := writeCSV(filepath.Join(*out, "paths.csv"), command, append([][]string{head}, rows...)); err != nil {
		return err
	}

	rng = rand.New(rand.NewPCG(*seed, 3))
	varietyRows := [][]string{{"generation", "simulated_mean", "standard_error", "expected"}}
	for g, v := range meanVariety(rng, *small, first(*small), 60, *runs) {
		varietyRows = append(varietyRows, []string{strconv.Itoa(g), num(v.mean), num(v.se),
			num(expectedVariety(*small, first(*small), g))})
	}
	if err := writeCSV(filepath.Join(*out, "variety.csv"), command, varietyRows); err != nil {
		return err
	}

	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "seed": *seed, "runs": *runs, "start": *start,
		"small_copies": *small, "large_copies": *large,
		"small_fixed_share":        fixed,
		"small_fixed_expected":     float64(first(*small)) / float64(*small),
		"paths_at_last_generation": ended,
	})
}

// path is the number of copies of the variant in the generations 0, 1, ...,
// generations, in a population of n copies.
func path(rng *rand.Rand, n, k, generations int) []int {
	p := []int{k}
	for range generations {
		k = wf.Next(rng, n, k, 0)
		p = append(p, k)
	}
	return p
}

// fixedShare is the share of the runs in which the variant is fixed, from k of
// n copies.
func fixedShare(rng *rand.Rand, n, k, runs int) float64 {
	count := 0
	for range runs {
		if fixed, _ := wf.Fate(rng, n, k, 0); fixed {
			count++
		}
	}
	return float64(count) / float64(runs)
}

// variety is the chance that two copies differ, when k of n copies are the
// variant and the two copies are drawn with replacement: 2p(1-p).
func variety(n, k int) float64 {
	p := float64(k) / float64(n)
	return 2 * p * (1 - p)
}

// expectedVariety is the exact mean of variety after g generations. One
// generation multiplies it by 1 - 1/n.
func expectedVariety(n, k, g int) float64 {
	return variety(n, k) * math.Pow(1-1/float64(n), float64(g))
}

type estimate struct{ mean, se float64 }

// meanVariety is the mean of variety over the runs, with its standard error,
// in the generations 0, 1, ..., generations.
func meanVariety(rng *rand.Rand, n, k, generations, runs int) []estimate {
	sum := make([]float64, generations+1)
	squares := make([]float64, generations+1)
	for range runs {
		for g, c := range path(rng, n, k, generations) {
			v := variety(n, c)
			sum[g] += v
			squares[g] += v * v
		}
	}
	r := float64(runs)
	es := make([]estimate, generations+1)
	for g := range es {
		mean := sum[g] / r
		es[g] = estimate{mean, math.Sqrt(math.Max(0, squares[g]/r-mean*mean) / (r - 1))}
	}
	return es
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
