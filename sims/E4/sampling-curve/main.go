// Command sampling-curve draws fossils from two worlds that do not change, and
// counts the kinds. It is the simulation of E4, Chapter 16.
//
//	go run ./E4/sampling-curve -out E4/sampling-curve/out
//
// A world has S kinds, and one draw gives the kind i with the chance p_i. After n
// draws a kind is still missing with the chance (1 - p_i)^n, so the mean number
// of kinds found is
//
//	sum of 1 - (1 - p_i)^n
//
// It never falls when n grows, and it is never above S. The number of kinds in
// the world stays the same all the time: only the sample grows.
//
// World A has more kinds than world B, but fewer of its fossils have been
// collected. The raw counts then put B first. Equal samples, here the first
// fossils of each collection, put A first. The numbers are made up.
//
// The program writes curve.csv, kinds.csv and summary.json. With no -out it
// prints the tables only.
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
	"sort"
	"strconv"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "sampling-curve:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("sampling-curve", flag.ContinueOnError)
	fs.SetOutput(w)
	kindsA := fs.Int("kinds-a", 150, "the kinds that live in world A")
	kindsB := fs.Int("kinds-b", 60, "the kinds that live in world B")
	fossilsA := fs.Int("fossils-a", 100, "the fossils collected from world A")
	fossilsB := fs.Int("fossils-b", 1000, "the fossils collected from world B")
	unevenA := fs.Float64("uneven-a", 1, "how uneven the kinds of world A are: 0 makes all equally common, 1 makes the second kind half as common as the first and the third one third as common")
	unevenB := fs.Float64("uneven-b", 1, "the same for world B")
	repeats := fs.Int("repeats", 2000, "how many times both collections are made")
	seed := fs.Uint64("seed", 1, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints its tables only")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case min(*kindsA, *kindsB) < 1 || max(*kindsA, *kindsB) > 2000:
		return errors.New("-kinds-a and -kinds-b must be from 1 to 2,000")
	case min(*fossilsA, *fossilsB) < 1 || max(*fossilsA, *fossilsB) > 100000:
		return errors.New("-fossils-a and -fossils-b must be from 1 to 100,000")
	case !(*unevenA >= 0 && *unevenA <= 5 && *unevenB >= 0 && *unevenB <= 5):
		return errors.New("-uneven-a and -uneven-b must be from 0 to 5")
	case *repeats < 1 || *repeats > 100000 || *repeats*max(*fossilsA, *fossilsB) > 100000000:
		return errors.New("-repeats must be from 1 to 100,000, with at most 100,000,000 fossils in all")
	}
	worlds := [2][]float64{shares(*kindsA, *unevenA), shares(*kindsB, *unevenB)}
	raw := [2]int{*fossilsA, *fossilsB}
	equal, most := min(raw[0], raw[1]), max(raw[0], raw[1])

	// The first repeat is the pair of collections that the tables show.
	marks := steps(most, raw[:]...)
	var first [2][]int // world, fossils drawn
	var tally [2][]int // world, fossils of each kind in the raw collection
	sums := [2][]float64{make([]float64, len(marks)), make([]float64, len(marks))}
	rawRight, equalRight := 0, 0
	rngs := [2]*rand.Rand{rand.New(rand.NewPCG(*seed, 1)), rand.New(rand.NewPCG(*seed, 2))}
	for r := range *repeats {
		var found [2][]int
		for i, p := range worlds {
			var kinds []int
			found[i], kinds = draw(rngs[i], p, most)
			for j, n := range marks {
				sums[i][j] += float64(found[i][n]) / float64(*repeats)
			}
			if r == 0 {
				first[i], tally[i] = found[i], make([]int, len(p))
				for _, kind := range kinds[:raw[i]] {
					tally[i][kind]++
				}
			}
		}
		if order(found[0][raw[0]], found[1][raw[1]]) == order(*kindsA, *kindsB) {
			rawRight++
		}
		if order(found[0][equal], found[1][equal]) == order(*kindsA, *kindsB) {
			equalRight++
		}
	}

	fmt.Fprintf(w, "World A has %s kinds and world B has %s. The worlds do not change: only the samples grow.\n\n", whole(*kindsA), whole(*kindsB))
	fmt.Fprintf(w, "%8s %18s %12s %18s %12s\n", "fossils", "kinds found in A", "exact mean", "kinds found in B", "exact mean")
	for _, n := range marks {
		if n > 0 {
			fmt.Fprintf(w, "%8s %18d %12.1f %18d %12.1f\n", whole(n), first[0][n], expected(worlds[0], n), first[1][n], expected(worlds[1], n))
		}
	}
	fmt.Fprintf(w, "\nRaw counts: %s fossils of A hold %d kinds, and %s fossils of B hold %d.\n", whole(raw[0]), first[0][raw[0]], whole(raw[1]), first[1][raw[1]])
	fmt.Fprintf(w, "Equal samples: %s fossils of A hold %d kinds, and %s fossils of B hold %d.\n", whole(equal), first[0][equal], whole(equal), first[1][equal])
	fmt.Fprintf(w, "In %s repeats the raw counts put the worlds in the right order %s times, and equal samples %s times.\n", whole(*repeats), whole(rawRight), whole(equalRight))
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./E4/sampling-curve -kinds-a %d -kinds-b %d -fossils-a %d -fossils-b %d -uneven-a %g -uneven-b %g -repeats %d -seed %d -out E4/sampling-curve/out\n",
		*kindsA, *kindsB, raw[0], raw[1], *unevenA, *unevenB, *repeats, *seed)
	curve := [][]string{{"fossils", "a_one_sample", "a_simulated_mean", "a_exact_mean", "b_one_sample", "b_simulated_mean", "b_exact_mean"}}
	for j, n := range marks {
		row := []string{strconv.Itoa(n)}
		for i := range worlds {
			row = append(row, strconv.Itoa(first[i][n]), num(sums[i][j]), num(expected(worlds[i], n)))
		}
		curve = append(curve, row)
	}
	kinds := [][]string{{"world", "kind", "chance_in_one_draw", "fossils_in_the_raw_collection"}}
	for i, name := range []string{"A", "B"} {
		for k, p := range worlds[i] {
			kinds = append(kinds, []string{name, strconv.Itoa(k + 1), num(p), strconv.Itoa(tally[i][k])})
		}
	}
	for name, rows := range map[string][][]string{"curve.csv": curve, "kinds.csv": kinds} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	world := func(i int) map[string]any {
		return map[string]any{
			"kinds": len(worlds[i]), "raw_fossils": raw[i], "raw_kinds": first[i][raw[i]], "raw_exact_mean": round(expected(worlds[i], raw[i])),
			"equal_kinds": first[i][equal], "equal_exact_mean": round(expected(worlds[i], equal)), "equal_exact_spread": round(spread(worlds[i], equal)),
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "seed": *seed, "repeats": *repeats, "equal_fossils": equal,
		"world_a": world(0), "world_b": world(1), "raw_order_right": rawRight, "equal_order_right": equalRight,
	})
}

// steps gives the sample sizes 0, 1, 2, 5, 10, 20, 50 and so on up to most, with
// the extra sizes in their places.
func steps(most int, extra ...int) []int {
	list := append([]int{0}, extra...)
	for ten := 1; ten <= most; ten *= 10 {
		for _, m := range []int{1, 2, 5} {
			if m*ten <= most {
				list = append(list, m*ten)
			}
		}
	}
	slices.Sort(list)
	return slices.Compact(list)
}

// shares gives the kind number i a chance in the ratio 1/i to the power uneven.
func shares(kinds int, uneven float64) []float64 {
	list, sum := make([]float64, kinds), 0.0
	for i := range list {
		list[i] = math.Pow(float64(i+1), -uneven)
		sum += list[i]
	}
	for i := range list {
		list[i] /= sum
	}
	return list
}

// draw takes n fossils from a world, one after the other. It gives the number of
// kinds found after 0, 1, 2 and up to n of them, and the kind of each fossil.
func draw(rng *rand.Rand, p []float64, n int) (found, kinds []int) {
	upTo, sum := make([]float64, len(p)), 0.0
	for i, x := range p {
		sum += x
		upTo[i] = sum
	}
	upTo[len(upTo)-1] = 1
	seen := make([]bool, len(p))
	found, kinds = make([]int, n+1), make([]int, n)
	for j := range n {
		x := rng.Float64()
		k := sort.Search(len(upTo), func(i int) bool { return x < upTo[i] })
		found[j+1], kinds[j] = found[j], k
		if !seen[k] {
			seen[k] = true
			found[j+1]++
		}
	}
	return found, kinds
}

// expected is the exact mean number of kinds in n draws.
func expected(p []float64, n int) float64 {
	sum := 0.0
	for _, x := range p {
		sum += 1 - math.Pow(1-x, float64(n))
	}
	return sum
}

// spread is the exact standard deviation of the number of kinds in n draws. Two
// kinds with the chances x and y are both missing with the chance (1 - x - y)^n.
func spread(p []float64, n int) float64 {
	v := 0.0
	for i, x := range p {
		a := math.Pow(1-x, float64(n))
		v += a * (1 - a)
		for _, y := range p[:i] {
			v += 2 * (math.Pow(max(0, 1-x-y), float64(n)) - a*math.Pow(1-y, float64(n)))
		}
	}
	return math.Sqrt(max(0, v))
}

// order is 1 when a is above b, -1 when it is below, and 0 when they are equal.
func order(a, b int) int {
	switch {
	case a > b:
		return 1
	case a < b:
		return -1
	}
	return 0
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
