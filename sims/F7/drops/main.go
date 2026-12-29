// Command drops lets molecules fall by chance into many small wells and counts
// the empty ones. It is the simulation of F7, Chapter 9.
//
//	go run ./F7/drops -out F7/drops/out
//
// Each molecule takes each of w wells with the same chance, independently of
// the others. After N molecules the expected share of empty wells is
// (1 - 1/w)^N. With m = N/w molecules for each well and many wells this is close
// to e^(-m). So a reader who sees only which wells are empty computes the mean
// back:
//
//	m = -ln(share of empty wells)
//
// The program does this many times for each mean, first with the same number
// of molecules in each run. The spread of the answers then comes from the wells
// only. Then it takes each sample by chance from a large and well mixed tube, so
// that the number of molecules differs from run to run too, by the rule of
// Poisson. A person who wants to know what is in the tube has both kinds of
// spread.
//
// It prints a table and, with -out, writes wells.csv (the table), counts.csv
// (how many wells hold 0, 1, 2 and more molecules in the first run) and
// summary.json.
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

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "drops:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("drops", flag.ContinueOnError)
	fs.SetOutput(w)
	wells := fs.Int("wells", 20000, "the number of wells, from 10 to 1000000")
	list := fs.String("means", "0.1,0.5,0.69,1,2,4,6", "the mean numbers of molecules for each well, from 0.001 to 20, with commas between them")
	runs := fs.Int("runs", 400, "the number of runs for each mean, from 2 to 100000")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output files; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *wells < 10 || *wells > 1000000 || *runs < 2 || *runs > 100000 {
		return errors.New("-wells must be from 10 to 1000000 and -runs from 2 to 100000")
	}
	means, err := numbers(*list)
	if err != nil {
		return err
	}
	rng := rand.New(rand.NewPCG(*seed, 1))
	rows := []row{}
	counts := [][]string{{"mean", "molecules_in_the_well", "wells", "expected_wells"}}
	for _, m := range means {
		counts = append(counts, countRows(rng, *wells, m)...)
		rows = append(rows, measure(rng, *wells, m, *runs))
	}
	report(w, rows, *wells, *runs)
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated: go run ./F7/drops -wells %d -means %s -runs %d -seed %d -out F7/drops/out\n", *wells, *list, *runs, *seed)
	for name, table := range map[string][][]string{"wells.csv": wellRows(rows), "counts.csv": counts} {
		if err := writeCSV(filepath.Join(*out, name), comment, table); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "seed": *seed, "wells": *wells, "runs": *runs, "means": rows, "mean_at_which_half_are_empty": round(math.Ln2),
	})
}

// numbers reads the list of means.
func numbers(list string) ([]float64, error) {
	means := []float64{}
	for _, s := range strings.Split(list, ",") {
		m, err := strconv.ParseFloat(strings.TrimSpace(s), 64)
		if err != nil || !(m >= 0.001 && m <= 20) {
			return nil, fmt.Errorf("-means has %q: write numbers from 0.001 to 20 with commas between them", s)
		}
		means = append(means, m)
	}
	return means, nil
}

// fill lets the molecules fall and gives the number in each well.
func fill(rng *rand.Rand, molecules, wells int) []int {
	held := make([]int, wells)
	for range molecules {
		held[rng.IntN(wells)]++
	}
	return held
}

// emptyShare is the share of the wells with no molecule.
func emptyShare(held []int) float64 {
	empty := 0
	for _, n := range held {
		if n == 0 {
			empty++
		}
	}
	return float64(empty) / float64(len(held))
}

// meanFrom is what a reader computes from the share of empty wells. With no
// empty well there is no answer, and the result is infinite.
func meanFrom(empty float64) float64 { return math.Abs(math.Log(empty)) }

// taken is the number of molecules in a sample that is taken by chance from a
// large tube, when the mean is given. The molecules come at random places along
// a line with a mean distance of 1, and all up to the mean are in the sample.
// This is the distribution of Poisson.
func taken(rng *rand.Rand, mean float64) int {
	n := 0
	for place := rng.ExpFloat64(); place <= mean; place += rng.ExpFloat64() {
		n++
	}
	return n
}

// row is one mean with what the reader finds.
type row struct {
	Mean      float64 `json:"mean"`
	Molecules int     `json:"molecules"`
	Empty     float64 `json:"empty_share"`
	Exact     float64 `json:"expected_empty_share"`
	Limit     float64 `json:"e_to_minus_m"`
	Back      float64 `json:"mean_computed_back"`
	Spread    float64 `json:"spread"`
	Sampled   float64 `json:"spread_with_a_sample_by_chance"`
	Full      int     `json:"runs_with_no_empty_well"`
}

// measure makes the runs for one mean. A run with no empty well gives no answer
// and is counted apart.
func measure(rng *rand.Rand, wells int, m float64, runs int) row {
	n := int(math.Round(m * float64(wells)))
	r := row{Mean: m, Molecules: n, Exact: math.Pow(1-1/float64(wells), float64(n)), Limit: math.Exp(-m)}
	same, sampled := []float64{}, []float64{}
	for range runs {
		empty := emptyShare(fill(rng, n, wells))
		r.Empty += empty / float64(runs)
		if empty == 0 {
			r.Full++
		} else {
			same = append(same, meanFrom(empty))
		}
		if empty := emptyShare(fill(rng, taken(rng, m*float64(wells)), wells)); empty > 0 {
			sampled = append(sampled, meanFrom(empty))
		}
	}
	r.Back, r.Spread = meanAndSpread(same)
	_, r.Sampled = meanAndSpread(sampled)
	return r
}

// meanAndSpread gives zeros when there are fewer than two numbers.
func meanAndSpread(xs []float64) (mean, sd float64) {
	if len(xs) < 2 {
		return 0, 0
	}
	for _, x := range xs {
		mean += x
	}
	mean /= float64(len(xs))
	for _, x := range xs {
		sd += (x - mean) * (x - mean) / float64(len(xs)-1)
	}
	return mean, math.Sqrt(sd)
}

func report(w io.Writer, rows []row, wells, runs int) {
	fmt.Fprintf(w, "%d wells, %d runs for each mean:\n", wells, runs)
	fmt.Fprintf(w, "%6s %10s %9s %9s %15s %16s %17s\n", "mean", "molecules", "empty", "e^(-m)", "computed back", "spread (wells)", "spread (+ sample)")
	for _, r := range rows {
		fmt.Fprintf(w, "%6g %10d %7.2f %% %7.2f %% %15.4f %16.4f %17.4f\n", r.Mean, r.Molecules, 100*r.Empty, 100*r.Limit, r.Back, r.Spread, r.Sampled)
		if r.Full > 0 {
			fmt.Fprintf(w, "       %d of %d runs had no empty well and gave no answer\n", r.Full, runs)
		}
	}
	fmt.Fprintf(w, "Half of the wells are empty at m = ln 2 = %.4f.\n", math.Ln2)
}

func wellRows(rows []row) [][]string {
	table := [][]string{{"mean", "molecules", "empty_share", "expected_empty_share", "e_to_minus_m", "mean_computed_back", "spread", "spread_with_a_sample_by_chance", "runs_with_no_empty_well"}}
	for _, r := range rows {
		table = append(table, []string{num(r.Mean), strconv.Itoa(r.Molecules), num(r.Empty), num(r.Exact), num(r.Limit), num(r.Back), num(r.Spread), num(r.Sampled), strconv.Itoa(r.Full)})
	}
	return table
}

// countRows fills the wells once and counts the wells with 0, 1, 2 and more
// molecules, beside the number that the rule of Poisson expects.
func countRows(rng *rand.Rand, wells int, m float64) [][]string {
	seen := map[int]int{}
	most := 0
	for _, n := range fill(rng, int(math.Round(m*float64(wells))), wells) {
		seen[n]++
		most = max(most, n)
	}
	rows := [][]string{}
	share := math.Exp(-m)
	for n := 0; n <= most; n++ {
		rows = append(rows, []string{num(m), strconv.Itoa(n), strconv.Itoa(seen[n]), num(float64(wells) * share)})
		share *= m / float64(n+1)
	}
	return rows
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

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
