// Command cycles copies molecules with a chance p in each round, in many tubes.
// It is the simulation of F7, Chapter 9.
//
//	go run ./F7/cycles -out F7/cycles/out
//
// In each cycle each molecule is copied with the chance p, independently of all
// others. So a tube with N molecules has on average N(1 + p) after the cycle,
// and N(1 + p)^n after n cycles. The number in one tube differs from this mean,
// because the first few molecules are copied or missed by chance, and each miss
// at the start is copied into all later cycles.
//
// The program asks for each molecule by a random number of its own as long as
// the tube holds fewer than 10,000. After that it draws the number of copies
// from the normal distribution with the same mean and the same spread. The
// error of this step is far below the spread that the early cycles leave.
//
// It then follows a tenfold dilution series until each tube crosses a threshold,
// and reads the cycle between two whole cycles on a logarithmic scale.
//
// It prints two tables and, with -out, writes copies.csv (the mean and the spread
// after each cycle), tubes.csv (single tubes that start with one molecule),
// dilution.csv and summary.json.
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
	"slices"
	"strconv"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "cycles:", err)
		os.Exit(1)
	}
}

// oneByOne is the number of molecules up to which each has its own random number.
const oneByOne = 10000

var starts = []int64{1, 10, 1000}
var dilutions = []int64{1000000, 100000, 10000, 1000, 100, 10, 1}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("cycles", flag.ContinueOnError)
	fs.SetOutput(w)
	p := fs.Float64("p", 0.9, "the chance that a molecule is copied in one cycle, from 0.1 to 1")
	cycles := fs.Int("cycles", 30, "the number of cycles, from 1 to 40")
	tubes := fs.Int("tubes", 1000, "the number of tubes for each start, from 2 to 100000")
	threshold := fs.Float64("threshold", 1e10, "the number of molecules at which a tube is seen, from 1e7 to 1e14")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output files; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*p >= 0.1 && *p <= 1) {
		return errors.New("-p must be from 0.1 to 1")
	}
	if *cycles < 1 || *cycles > 40 || *tubes < 2 || *tubes > 100000 {
		return errors.New("-cycles must be from 1 to 40 and -tubes from 2 to 100000")
	}
	if !(*threshold >= 1e7 && *threshold <= 1e14) {
		return errors.New("-threshold must be from 1e7 to 1e14")
	}
	rng := rand.New(rand.NewPCG(*seed, 1))

	groups := map[int64][][]int64{}
	for _, start := range starts {
		groups[start] = many(rng, start, *p, *cycles, *tubes)
	}
	lines := series(rng, *p, *threshold, *tubes)
	reportCopies(w, groups, *p, *cycles, *tubes)
	reportSeries(w, lines, *p, *threshold)
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated: go run ./F7/cycles -p %g -cycles %d -tubes %d -threshold %g -seed %d -out F7/cycles/out\n", *p, *cycles, *tubes, *threshold, *seed)
	for name, rows := range map[string][][]string{
		"copies.csv": copyRows(groups, *p, *cycles), "tubes.csv": tubeRows(groups[1]), "dilution.csv": lineRows(lines),
	} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "seed": *seed, "p": *p, "cycles": *cycles, "tubes": *tubes, "threshold": *threshold,
		"after_the_last_cycle": ends(groups, *p, *cycles), "dilution": lines,
		"cycles_for_a_tenfold_dilution": round(tenfold(*p)), "cycles_for_a_tenfold_dilution_at_p_1": round(tenfold(1)),
	})
}

// copied is the number of n molecules that are copied in one cycle.
func copied(rng *rand.Rand, n int64, p float64) int64 {
	if p == 1 {
		return n
	}
	if n >= oneByOne {
		x := float64(n)*p + math.Sqrt(float64(n)*p*(1-p))*rng.NormFloat64()
		return min(n, max(0, int64(math.Round(x))))
	}
	yes := int64(0)
	for range n {
		if rng.Float64() < p {
			yes++
		}
	}
	return yes
}

// follow gives the number of molecules in one tube before the first cycle and
// after each one.
func follow(rng *rand.Rand, start int64, p float64, cycles int) []int64 {
	course := []int64{start}
	for range cycles {
		n := course[len(course)-1]
		course = append(course, n+copied(rng, n, p))
	}
	return course
}

func many(rng *rand.Rand, start int64, p float64, cycles, tubes int) [][]int64 {
	courses := make([][]int64, tubes)
	for i := range courses {
		courses[i] = follow(rng, start, p, cycles)
	}
	return courses
}

// expected is the mean number after n cycles, N(1 + p)^n.
func expected(start int64, p float64, n int) float64 {
	return float64(start) * math.Pow(1+p, float64(n))
}

// expectedSpread is the standard deviation after n cycles as a share of the
// mean: the square root of (1 - p)/(1 + p) (1 - (1 + p)^-n)/N.
func expectedSpread(start int64, p float64, n int) float64 {
	return math.Sqrt((1 - p) / (1 + p) * (1 - math.Pow(1+p, -float64(n))) / float64(start))
}

// tenfold is the number of cycles in which the mean becomes ten times as large.
func tenfold(p float64) float64 { return 1 / math.Log10(1+p) }

// after gives the numbers of all tubes after n cycles.
func after(courses [][]int64, n int) []float64 {
	xs := make([]float64, len(courses))
	for i, c := range courses {
		xs[i] = float64(c[n])
	}
	return xs
}

func meanAndSpread(xs []float64) (mean, sd float64) {
	for _, x := range xs {
		mean += x
	}
	mean /= float64(len(xs))
	for _, x := range xs {
		sd += (x - mean) * (x - mean) / float64(len(xs)-1)
	}
	return mean, math.Sqrt(sd)
}

// crossing is the cycle at which a tube reaches the threshold. Between two whole
// cycles the logarithm of the number is taken to rise on a straight line.
func crossing(rng *rand.Rand, start int64, p, threshold float64) float64 {
	n := start
	for cycle := 0; ; cycle++ {
		next := n + copied(rng, n, p)
		if float64(next) >= threshold {
			return float64(cycle) + math.Log(threshold/float64(n))/math.Log(float64(next)/float64(n))
		}
		n = next
	}
}

// line is one row of the dilution series.
type line struct {
	Start   int64   `json:"start"`
	Cycle   float64 `json:"cycle"`
	Spread  float64 `json:"spread"`
	Perfect float64 `json:"cycle_at_p_1"`
}

func series(rng *rand.Rand, p, threshold float64, tubes int) []line {
	lines := []line{}
	for _, start := range dilutions {
		xs := make([]float64, tubes)
		for i := range xs {
			xs[i] = crossing(rng, start, p, threshold)
		}
		mean, sd := meanAndSpread(xs)
		lines = append(lines, line{start, round(mean), round(sd), round(math.Log2(threshold / float64(start)))})
	}
	return lines
}

func reportCopies(w io.Writer, groups map[int64][][]int64, p float64, cycles, tubes int) {
	fmt.Fprintf(w, "%d tubes for each start, %d cycles, each molecule is copied with the chance %g:\n", tubes, cycles, p)
	fmt.Fprintf(w, "%6s %19s %19s %7s %19s %19s\n", "start", "mean", "N(1 + p)^n", "spread", "fewest", "most")
	for _, start := range starts {
		xs := after(groups[start], cycles)
		mean, sd := meanAndSpread(xs)
		fmt.Fprintf(w, "%6d %19s %19s %5.1f %% %19s %19s\n", start, group(mean), group(expected(start, p, cycles)), 100*sd/mean,
			group(slices.Min(xs)), group(slices.Max(xs)))
	}
}

func reportSeries(w io.Writer, lines []line, p, threshold float64) {
	fmt.Fprintf(w, "\nThe cycle at which a tube reaches %s molecules:\n", group(threshold))
	fmt.Fprintf(w, "%9s %8s %7s %10s\n", "start", "cycle", "spread", "with p = 1")
	for _, l := range lines {
		fmt.Fprintf(w, "%9s %8.2f %7.3f %10.2f\n", group(float64(l.Start)), l.Cycle, l.Spread, l.Perfect)
	}
	fmt.Fprintf(w, "A tenfold dilution costs 1/log10(1 + p) = %.2f cycles, and %.2f with p = 1.\n", tenfold(p), tenfold(1))
}

func ends(groups map[int64][][]int64, p float64, cycles int) []any {
	rows := []any{}
	for _, start := range starts {
		xs := after(groups[start], cycles)
		mean, sd := meanAndSpread(xs)
		rows = append(rows, map[string]any{
			"start": start, "mean": math.Round(mean), "expected": math.Round(expected(start, p, cycles)), "spread_share": round(sd / mean),
			"expected_spread_share": round(expectedSpread(start, p, cycles)), "fewest": slices.Min(xs), "most": slices.Max(xs),
		})
	}
	return rows
}

func copyRows(groups map[int64][][]int64, p float64, cycles int) [][]string {
	rows := [][]string{{"start", "cycle", "mean", "expected", "spread_share", "expected_spread_share", "fewest", "most"}}
	for _, start := range starts {
		for n := 0; n <= cycles; n++ {
			xs := after(groups[start], n)
			mean, sd := meanAndSpread(xs)
			rows = append(rows, []string{strconv.FormatInt(start, 10), strconv.Itoa(n), num(mean), num(expected(start, p, n)),
				num(sd / mean), num(expectedSpread(start, p, n)), num(slices.Min(xs)), num(slices.Max(xs))})
		}
	}
	return rows
}

// tubeRows has the course of the first tubes, at most twelve, that start with
// one molecule.
func tubeRows(courses [][]int64) [][]string {
	courses = courses[:min(12, len(courses))]
	header := []string{"cycle"}
	for i := range courses {
		header = append(header, "tube_"+strconv.Itoa(i+1))
	}
	rows := [][]string{header}
	for n := range courses[0] {
		row := []string{strconv.Itoa(n)}
		for _, c := range courses {
			row = append(row, strconv.FormatInt(c[n], 10))
		}
		rows = append(rows, row)
	}
	return rows
}

func lineRows(lines []line) [][]string {
	rows := [][]string{{"start", "cycle", "spread", "cycle_at_p_1"}}
	for _, l := range lines {
		rows = append(rows, []string{strconv.FormatInt(l.Start, 10), num(l.Cycle), num(l.Spread), num(l.Perfect)})
	}
	return rows
}

// group writes a whole number with a comma between thousands.
func group(x float64) string {
	s := strconv.FormatFloat(math.Round(x), 'f', 0, 64)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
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
