// Command breeder keeps the animals with the largest value of a trait as
// parents and measures the next generation. It is the simulation of E1,
// Chapter 6.
//
//	go run ./E1/breeder -out E1/breeder/out
//
// The value of an animal is a + e. The part a comes from the genes and is
// inherited in an additive way; the part e comes from the surroundings and is
// not inherited. Over the population a has the variance h2 and e the variance
// 1 - h2, so the trait has the mean 0 and the standard deviation 1, and h2 is
// the heritability. Selection is by truncation: the top share of the animals
// become parents. Each young has two different parents from this group. Its
// part a is the mean of the two parts a of its parents, plus a random part of
// variance h2/2 for the shuffle of the genes in eggs and sperm.
//
// The selection differential S is the mean of the kept parents minus the mean
// of all animals before selection. The response R is the mean of the young
// minus the mean of all animals before selection. The breeder's equation says
// that R is h2 times S on average.
//
// It writes animals.csv (one generation, before and after), families.csv (the
// value of the young against the mean of its parents), response.csv (S and R
// for heritabilities from 0 to 1) and summary.json. With no -out it prints a
// summary of one line.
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
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "breeder:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("breeder", flag.ContinueOnError)
	fs.SetOutput(w)
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	h2 := fs.Float64("h2", 0.5, "the heritability of the trait, from 0 to 1")
	keep := fs.Float64("keep", 0.2, "the share of the animals that become parents")
	animals := fs.Int("animals", 500, "the number of animals in each generation")
	runs := fs.Int("runs", 2000, "the number of runs behind each mean")
	families := fs.Int("families", 300, "the number of families in families.csv")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a summary of one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*h2 >= 0 && *h2 <= 1) {
		return errors.New("-h2 must be from 0 to 1")
	}
	if !(*keep > 0 && *keep <= 1) || *animals < 2 || kept(*animals, *keep) < 2 {
		return errors.New("-keep must be above 0 and at most 1, and leave at least 2 parents")
	}
	if *runs < 2 || *families < 3 {
		return errors.New("-runs must be at least 2 and -families at least 3")
	}

	mean := repeat(rand.New(rand.NewPCG(*seed, 1)), *animals, *keep, *h2, *runs)
	if *out == "" {
		fmt.Fprintf(w, "h2=%g keep=%g runs=%d: S = %s, R = %s, h2 S = %s, standard error of the difference %s\n",
			*h2, *keep, *runs, num(mean.s), num(mean.r), num(*h2*mean.s), num(mean.se))
		return nil
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./E1/breeder -seed %d -h2 %g -keep %g -animals %d -runs %d -families %d -out E1/breeder/out\n",
		*seed, *h2, *keep, *animals, *runs, *families)

	one := generation(rand.New(rand.NewPCG(*seed, 2)), *animals, *keep, *h2)
	rows := [][]string{{"animal", "value_before", "kept", "value_young"}}
	for i, p := range one.parents {
		chosen := "0"
		if i < one.kept {
			chosen = "1"
		}
		rows = append(rows, []string{strconv.Itoa(i + 1), num(p.value()), chosen, num(one.young[i])})
	}
	if err := writeCSV(filepath.Join(*out, "animals.csv"), command, rows); err != nil {
		return err
	}

	xs, ys := familyValues(rand.New(rand.NewPCG(*seed, 3)), *families, *h2)
	rows = [][]string{{"mean_of_parents", "young"}}
	for i := range xs {
		rows = append(rows, []string{num(xs[i]), num(ys[i])})
	}
	if err := writeCSV(filepath.Join(*out, "families.csv"), command, rows); err != nil {
		return err
	}

	rng := rand.New(rand.NewPCG(*seed, 4))
	rows = [][]string{{"h2", "selection_differential", "response", "h2_times_s", "standard_error"}}
	for i := range 11 {
		h := float64(i) / 10
		e := repeat(rng, *animals, *keep, h, *runs)
		rows = append(rows, []string{num(h), num(e.s), num(e.r), num(h * e.s), num(e.se)})
	}
	if err := writeCSV(filepath.Join(*out, "response.csv"), command, rows); err != nil {
		return err
	}

	slope, slopeSE := regression(xs, ys)
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "seed": *seed, "h2": *h2, "keep": *keep, "animals": *animals, "runs": *runs,
		"mean_selection_differential":    mean.s,
		"mean_response":                  mean.r,
		"h2_times_s":                     *h2 * mean.s,
		"standard_error":                 mean.se,
		"one_run_selection_differential": one.differential(),
		"one_run_response":               one.response(),
		"families_slope":                 slope,
		"families_slope_standard_error":  slopeSE,
	})
}

// animal holds the inherited part a and the part e from the surroundings.
type animal struct{ a, e float64 }

func (x animal) value() float64 { return x.a + x.e }

// born draws an animal of the population before selection.
func born(rng *rand.Rand, h2 float64) animal {
	return animal{math.Sqrt(h2) * rng.NormFloat64(), math.Sqrt(1-h2) * rng.NormFloat64()}
}

// young draws the young of two parents.
func young(rng *rand.Rand, p, q animal, h2 float64) animal {
	return animal{(p.a+q.a)/2 + math.Sqrt(h2/2)*rng.NormFloat64(), math.Sqrt(1-h2) * rng.NormFloat64()}
}

// round is one generation: the parents with the largest value first, of which
// the first ones are kept, and the values of the young.
type round struct {
	parents []animal
	kept    int
	young   []float64
}

func kept(animals int, keep float64) int { return int(math.Round(keep * float64(animals))) }

func generation(rng *rand.Rand, animals int, keep, h2 float64) round {
	r := round{make([]animal, animals), kept(animals, keep), make([]float64, animals)}
	for i := range r.parents {
		r.parents[i] = born(rng, h2)
	}
	sort.Slice(r.parents, func(i, j int) bool { return r.parents[i].value() > r.parents[j].value() })
	for i := range r.young {
		p := rng.IntN(r.kept)
		q := rng.IntN(r.kept - 1)
		if q >= p { // a second parent that is not the first
			q++
		}
		r.young[i] = young(rng, r.parents[p], r.parents[q], h2).value()
	}
	return r
}

func meanValue(xs []animal) float64 {
	sum := 0.0
	for _, x := range xs {
		sum += x.value()
	}
	return sum / float64(len(xs))
}

func (r round) differential() float64 { return meanValue(r.parents[:r.kept]) - meanValue(r.parents) }

func (r round) response() float64 {
	sum := 0.0
	for _, y := range r.young {
		sum += y
	}
	return sum/float64(len(r.young)) - meanValue(r.parents)
}

// result holds the mean of S and of R over the runs, and the standard error of
// the mean of R - h2 S.
type result struct{ s, r, se float64 }

func repeat(rng *rand.Rand, animals int, keep, h2 float64, runs int) result {
	var s, r, d, dd float64
	n := float64(runs)
	for range runs {
		g := generation(rng, animals, keep, h2)
		x, y := g.differential(), g.response()
		s, r = s+x/n, r+y/n
		diff := y - h2*x
		d, dd = d+diff/n, dd+diff*diff/n
	}
	return result{s, r, math.Sqrt((dd - d*d) / (n - 1))}
}

// familyValues draws families with no selection: the mean value of two parents
// and the value of one young.
func familyValues(rng *rand.Rand, families int, h2 float64) (parents, values []float64) {
	for range families {
		p, q := born(rng, h2), born(rng, h2)
		parents = append(parents, (p.value()+q.value())/2)
		values = append(values, young(rng, p, q, h2).value())
	}
	return parents, values
}

// regression is the slope of the straight line of least squares, with its
// standard error.
func regression(xs, ys []float64) (slope, se float64) {
	n := float64(len(xs))
	var mx, my, xx, xy float64
	for i := range xs {
		mx, my = mx+xs[i]/n, my+ys[i]/n
	}
	for i := range xs {
		xx += (xs[i] - mx) * (xs[i] - mx)
		xy += (xs[i] - mx) * (ys[i] - my)
	}
	slope = xy / xx
	var left float64
	for i := range xs {
		d := ys[i] - my - slope*(xs[i]-mx)
		left += d * d
	}
	return slope, math.Sqrt(left / (n - 2) / xx)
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
