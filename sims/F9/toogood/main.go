// Command toogood compares two kinds of gardeners who count peas. It is the
// simulation of F9, Chapter 7.
//
//	go run ./F9/toogood -out F9/toogood/out
//
// The true ratio is 3 to 1 for everybody. The first kind of gardener counts a
// fixed number of seeds. The second kind sows a few seeds, counts, and stops as
// soon as the ratio looks right. Nobody writes a false number.
//
// For each count the program makes X2 (chi-square), the distance between the
// counts and the ratio. For the first kind its mean is k - 1, where k is the
// number of classes. For the second kind it is smaller.
//
// The program writes sums.csv, sowings.csv, result.txt and summary.json. With
// no -out it prints the result as text.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "toogood:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("toogood", flag.ContinueOnError)
	fs.SetOutput(w)
	ratio := fs.String("ratio", "3:1", "the true ratio, for example 3:1, 1:2:1 or 9:3:3:1")
	sowing := fs.Int("sowing", 40, "the seeds of one sowing")
	most := fs.Int("most", 5, "the number of sowings; the gardener who stops may stop earlier")
	stop := fs.Float64("stop", 0.2, "the ratio looks right when X2 is at most this")
	crosses := fs.Int("crosses", 7, "the crosses that each gardener makes")
	sum := fs.Float64("sum", 2.14, "count the gardeners with this sum of X2 or less; 2.14 is the sum of Mendel's seven crosses")
	gardens := fs.Int("gardens", 10000, "the number of gardeners of each kind")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	parts, err := parse(*ratio)
	switch {
	case err != nil:
		return err
	case *sowing < 1 || *sowing > 10000:
		return errors.New("-sowing must be from 1 to 10000")
	case *most < 1 || *most > 1000:
		return errors.New("-most must be from 1 to 1000")
	case !(*stop >= 0 && *stop <= 1000):
		return errors.New("-stop must be from 0 to 1000")
	case *crosses < 1 || *crosses > 100:
		return errors.New("-crosses must be from 1 to 100")
	case !(*sum >= 0 && *sum <= 1e6):
		return errors.New("-sum must be from 0 to 1000000")
	case *gardens < 2 || *gardens > 1000000:
		return errors.New("-gardens must be from 2 to 1000000")
	}

	honest := grow(rand.New(rand.NewPCG(*seed, 1)), parts, *sowing, *most, -1, *crosses, *gardens)
	stopping := grow(rand.New(rand.NewPCG(*seed, 2)), parts, *sowing, *most, *stop, *crosses, *gardens)
	mean := len(parts) - 1

	var text strings.Builder
	fmt.Fprintf(&text, "The true ratio is %s for all. There are %d gardeners of each kind, and each makes %d crosses.\n\n", *ratio, *gardens, *crosses)
	fmt.Fprintf(&text, "Fixed:    counts %d seeds for each cross.\n", *sowing**most)
	fmt.Fprintf(&text, "Stopping: sows %d seeds at a time and counts them all together. Stops when X2 is %s or less,\n          and after %d sowings in any case.\n\n", *sowing, num(*stop), *most)
	row := func(name, a, b string) { fmt.Fprintf(&text, "%-42s %9s %9s\n", name, a, b) }
	f2 := func(x float64) string { return strconv.FormatFloat(x, 'f', 2, 64) }
	f1 := func(x float64) string { return strconv.FormatFloat(x, 'f', 1, 64) }
	row("", "fixed", "stopping")
	row("mean X2 of one cross", f2(honest.meanFit()), f2(stopping.meanFit()))
	row(fmt.Sprintf("mean sum of X2 over %d crosses", *crosses), f2(honest.meanFit()*float64(*crosses)), f2(stopping.meanFit()*float64(*crosses)))
	row(fmt.Sprintf("sum of %s or less, gardeners in 100", num(*sum)), f1(100*honest.atMost(*sum)), f1(100*stopping.atMost(*sum)))
	row("mean seeds for one cross", f1(honest.meanSeeds()), f1(stopping.meanSeeds()))
	row("seeds of the first class, in 100", f2(100*honest.share()), f2(100*stopping.share()))
	fmt.Fprintf(&text, "\nFor a fixed number of seeds the mean X2 is the number of classes minus one: %d - 1 = %d.\n", len(parts), mean)
	text.WriteString("Nobody wrote a false number here, and the true ratio is the same in both columns.\nA small sum comes by chance too, but seldom. When it is far too small for chance, there is another\ncause. The sum does not say which one.\n")
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F9/toogood -ratio %s -sowing %d -most %d -stop %s -crosses %d -sum %s -gardens %d -seed %d -out F9/toogood/out\n",
		*ratio, *sowing, *most, num(*stop), *crosses, num(*sum), *gardens, *seed)
	if err := writeCSV(filepath.Join(*out, "sums.csv"), command, histogram(honest, stopping)); err != nil {
		return err
	}
	sowings := [][]string{{"sowings", "seeds", "crosses_that_end_here_fixed", "crosses_that_end_here_stopping"}}
	for i := range *most {
		sowings = append(sowings, []string{strconv.Itoa(i + 1), strconv.Itoa((i + 1) * *sowing), strconv.Itoa(honest.ends[i]), strconv.Itoa(stopping.ends[i])})
	}
	if err := writeCSV(filepath.Join(*out, "sowings.csv"), command, sowings); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "ratio": *ratio, "seeds_of_one_sowing": *sowing, "most_sowings": *most, "stop_at": *stop,
		"crosses": *crosses, "gardeners": *gardens, "seed": *seed, "sum_to_compare": *sum, "classes_minus_one": mean,
		"mean_x2_fixed": num(honest.meanFit()), "mean_x2_stopping": num(stopping.meanFit()),
		"share_with_sum_fixed": num(honest.atMost(*sum)), "share_with_sum_stopping": num(stopping.atMost(*sum)),
		"mean_seeds_stopping":     num(stopping.meanSeeds()),
		"share_first_class_fixed": num(honest.share()), "share_first_class_stopping": num(stopping.share()),
	})
}

// parse reads a ratio such as 9:3:3:1.
func parse(ratio string) ([]int, error) {
	var parts []int
	for s := range strings.SplitSeq(ratio, ":") {
		n, err := strconv.Atoi(s)
		if err != nil || n < 1 || n > 1000 {
			return nil, errors.New("-ratio must be whole numbers from 1 to 1000 with colons, for example 9:3:3:1")
		}
		parts = append(parts, n)
	}
	if len(parts) < 2 {
		return nil, errors.New("-ratio must have two classes or more")
	}
	return parts, nil
}

// crop is what all gardeners of one kind found.
type crop struct {
	crosses int
	sums    []float64 // for each gardener the sum of X2 over the crosses
	ends    []int     // how many crosses ended after 1, 2, 3 and more sowings
	seeds   int       // all seeds
	first   int       // the seeds of the first class
}

// grow lets the gardeners work. Each seed falls into a class by chance, with
// the true ratio. With a negative stop the gardener never stops early.
func grow(rng *rand.Rand, parts []int, sowing, most int, stop float64, crosses, gardens int) crop {
	whole := 0
	for _, p := range parts {
		whole += p
	}
	c := crop{crosses: crosses, sums: make([]float64, gardens), ends: make([]int, most)}
	counts := make([]int, len(parts))
	for g := range c.sums {
		for range crosses {
			clear(counts)
			x := 0.0
			for s := 1; s <= most; s++ {
				for range sowing {
					at, i := rng.IntN(whole), 0
					for at >= parts[i] {
						at -= parts[i]
						i++
					}
					counts[i]++
				}
				x = fit(counts, parts)
				if s == most || x <= stop {
					c.ends[s-1]++
					c.seeds += s * sowing
					break
				}
			}
			c.sums[g] += x
			c.first += counts[0]
		}
	}
	return c
}

// fit is X2: for each class the square of the counted number minus the expected
// one, divided by the expected one, and all classes added.
func fit(counts, parts []int) float64 {
	n, whole := 0, 0
	for i := range parts {
		n += counts[i]
		whole += parts[i]
	}
	x := 0.0
	for i := range parts {
		expected := float64(n*parts[i]) / float64(whole)
		d := float64(counts[i]) - expected
		x += d * d / expected
	}
	return x
}

func (c crop) meanFit() float64 {
	sum := 0.0
	for _, s := range c.sums {
		sum += s
	}
	return sum / float64(len(c.sums)*c.crosses)
}

// atMost is the share of the gardeners with this sum of X2 or a smaller one.
func (c crop) atMost(sum float64) float64 {
	n := 0
	for _, s := range c.sums {
		if s <= sum {
			n++
		}
	}
	return float64(n) / float64(len(c.sums))
}

func (c crop) meanSeeds() float64 { return float64(c.seeds) / float64(len(c.sums)*c.crosses) }

func (c crop) share() float64 { return float64(c.first) / float64(c.seeds) }

// histogram counts the gardeners by their sum of X2, in steps of one. The last
// row holds everything from 40 steps on.
func histogram(a, b crop) [][]string {
	var n [2][41]int
	last := 0
	for i, c := range []crop{a, b} {
		for _, s := range c.sums {
			at := int(min(s, 40))
			n[i][at]++
			last = max(last, at)
		}
	}
	rows := [][]string{{"sum_from", "gardeners_fixed", "gardeners_stopping"}}
	for at := 0; at <= last; at++ {
		rows = append(rows, []string{strconv.Itoa(at), strconv.Itoa(n[0][at]), strconv.Itoa(n[1][at])})
	}
	return rows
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
