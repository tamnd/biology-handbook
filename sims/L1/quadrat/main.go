// Command quadrat throws squares on a field of plants and counts the plants in
// each square. It is the simulation of L1, Chapter 1.
//
//	go run ./L1/quadrat -out L1/quadrat/out
//
// Three fields have the same number of plants. In the random field each plant
// stands at a place that chance picks, with no regard to the others. In the
// clumped field the plants stand in families: chance picks the middle of each
// family, and its plants stand round it. In the even field the ground is cut
// into equal cells, and one plant stands somewhere in each cell.
//
// The same squares fall on all three fields. When plants stand at random, the
// variance of the counts equals their mean, so the ratio of the two is 1. It is
// above 1 for clumps and below 1 for the even field. The exact ratio of each
// field is known, and the program writes it beside the count.
//
// A field has no edge: a plant or a square that passes one side comes in again
// at the other side. The numbers are made up. One seed gives one result.
//
// It writes plants.csv (the plants of one corner of each field), throws.csv (the
// first 20 squares), counts.csv (how many squares hold n plants), sizes.csv (the
// ratio for squares of other sizes) and summary.json. With no -out it prints one
// line for each field.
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
		fmt.Fprintln(os.Stderr, "quadrat:", err)
		os.Exit(1)
	}
}

const (
	corner     = 8.0 // the side of the corner in plants.csv, in metres
	listThrows = 20  // the squares in throws.csv
	sizeFields = 20  // the fields for each size in sizes.csv
)

var names = [3]string{"random", "clumped", "even"}

// plan holds the numbers of a survey. Lengths are in metres.
type plan struct {
	side   int     // the side of the field
	cells  int     // the cells along one side of the even field; it has cells x cells plants
	family int     // the plants in one family of the clumped field
	spread float64 // the standard deviation of the way from the middle of a family to a plant, in each direction
}

type place struct{ x, y float64 }

// field holds the plants of a field, sorted into cells of one square metre so
// that a count need not look at each plant.
type field struct {
	side int
	bins [][]place
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("quadrat", flag.ContinueOnError)
	fs.SetOutput(w)
	side := fs.Int("side", 100, "the side of the field, in metres")
	density := fs.Float64("density", 4, "the plants on one square metre")
	size := fs.Float64("size", 1, "the side of the square that is thrown, in metres")
	squares := fs.Int("squares", 1000, "the number of squares thrown")
	family := fs.Int("family", 10, "the plants in one family of the clumped field")
	spread := fs.Float64("spread", 0.3, "how far the plants of a family stand from its middle, in metres")
	seed := fs.Uint64("seed", 1, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line for each field")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *side < 20 || *side > 1000 {
		return errors.New("-side must be from 20 to 1000")
	}
	if !(*density >= 0.01 && *density <= 100) || *density*float64(*side**side) > 4e6 {
		return errors.New("-density must be from 0.01 to 100, with at most 4,000,000 plants on the field")
	}
	if !(*size >= 0.05 && *size <= float64(*side)/4) {
		return errors.New("-size must be from 0.05 to a quarter of the side of the field")
	}
	if *squares < 2 || *squares > 1000000 {
		return errors.New("-squares must be from 2 to 1,000,000")
	}
	if !(*spread >= 0.001 && *spread <= float64(*side)/20) {
		return errors.New("-spread must be from 0.001 to one twentieth of the side of the field")
	}
	p := plan{*side, int(math.Round(float64(*side) * math.Sqrt(*density))), *family, *spread}
	if p.family < 1 || p.plants() < 20*p.family {
		return errors.New("-family must be at least 1, and the field must hold at least 20 families")
	}

	rng := rand.New(rand.NewPCG(*seed, 1))
	fields := p.fields(rng)
	thrown := make([]place, *squares)
	counts := [3][]int{}
	for i := range thrown {
		thrown[i] = place{rng.Float64() * float64(p.side), rng.Float64() * float64(p.side)}
		for f := range fields {
			counts[f] = append(counts[f], fields[f].count(thrown[i], *size))
		}
	}
	if *out == "" {
		for f, name := range names {
			mean, variance := moments(counts[f])
			fmt.Fprintf(w, "%-8s %d squares: mean %.3f (exact %.3f), variance %.3f, variance/mean %.3f (exact %.3f)\n", name, *squares, mean, p.mean(f, *size), variance, variance/mean, p.ratio(f, *size))
		}
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./L1/quadrat -side %d -density %g -size %g -squares %d -family %d -spread %g -seed %d -out L1/quadrat/out\n", *side, *density, *size, *squares, *family, *spread, *seed)
	plants := [][]string{{"field", "x_metres", "y_metres"}}
	for f, name := range names {
		for _, bin := range fields[f].bins {
			for _, at := range bin {
				if at.x < corner && at.y < corner {
					plants = append(plants, []string{name, fixed(at.x), fixed(at.y)})
				}
			}
		}
	}
	throws := [][]string{{"square", "x_metres", "y_metres", names[0], names[1], names[2]}}
	for i := range min(listThrows, *squares) {
		throws = append(throws, []string{strconv.Itoa(i + 1), fixed(thrown[i].x), fixed(thrown[i].y), strconv.Itoa(counts[0][i]), strconv.Itoa(counts[1][i]), strconv.Itoa(counts[2][i])})
	}
	largest, tally := 0, [3]map[int]int{{}, {}, {}}
	for f := range counts {
		for _, n := range counts[f] {
			tally[f][n]++
			largest = max(largest, n)
		}
	}
	table := [][]string{{"plants", "squares_random", "squares_clumped", "squares_even", "squares_expected_by_poisson"}}
	for n := range largest + 1 {
		table = append(table, []string{strconv.Itoa(n), strconv.Itoa(tally[0][n]), strconv.Itoa(tally[1][n]), strconv.Itoa(tally[2][n]), num(float64(*squares) * poisson(n, p.mean(0, *size)))})
	}
	sizes := [][]string{{"square_side_metres", "mean_plants", "ratio_random", "exact_random", "ratio_clumped", "exact_clumped", "ratio_even", "exact_even"}}
	for _, a := range []float64{0.1, 0.2, 0.5, 1, 2, 5} {
		row := []string{num(a), num(p.mean(0, a))}
		for f := range names {
			squared := p.survey(rng, f, a, sizeFields, *squares)
			sum := 0.0
			for _, v := range squared {
				sum += v / sizeFields
			}
			row = append(row, num(sum/p.mean(f, a)), num(p.ratio(f, a)))
		}
		sizes = append(sizes, row)
	}
	for name, rows := range map[string][][]string{"plants.csv": plants, "throws.csv": throws, "counts.csv": table, "sizes.csv": sizes} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	summary := map[string]any{"simulated": true, "made_up_numbers": true, "seed": *seed, "side": *side, "plants": p.plants(), "size": *size, "squares": *squares, "family": *family, "spread": *spread}
	for f, name := range names {
		mean, variance := moments(counts[f])
		summary[name] = map[string]any{"mean": round(mean), "exact_mean": round(p.mean(f, *size)), "variance": round(variance), "variance_over_mean": round(variance / mean), "exact_variance_over_mean": round(p.ratio(f, *size)), "empty_squares": tally[f][0]}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), summary)
}

func (p plan) plants() int { return p.cells * p.cells }

// families is the number of families of the clumped field.
func (p plan) families() int { return p.plants() / p.family }

// fields plants the three fields.
func (p plan) fields(rng *rand.Rand) [3]*field {
	return [3]*field{p.plant(rng, 0), p.plant(rng, 1), p.plant(rng, 2)}
}

// plant makes one field: 0 is random, 1 is clumped and 2 is even.
func (p plan) plant(rng *rand.Rand, kind int) *field {
	f, side := &field{p.side, make([][]place, p.side*p.side)}, float64(p.side)
	switch kind {
	case 0:
		for range p.plants() {
			f.add(rng.Float64()*side, rng.Float64()*side)
		}
	case 1:
		for range p.families() {
			x, y := rng.Float64()*side, rng.Float64()*side
			for range p.family {
				f.add(x+p.spread*rng.NormFloat64(), y+p.spread*rng.NormFloat64())
			}
		}
	case 2:
		c := side / float64(p.cells)
		for i := range p.cells {
			for j := range p.cells {
				f.add((float64(i)+rng.Float64())*c, (float64(j)+rng.Float64())*c)
			}
		}
	}
	return f
}

// wrap brings a length back into the field.
func wrap(x, side float64) float64 {
	if x = math.Mod(x, side); x < 0 {
		x += side
	}
	if x >= side {
		x = 0
	}
	return x
}

func (f *field) add(x, y float64) {
	x, y = wrap(x, float64(f.side)), wrap(y, float64(f.side))
	bin := int(x)*f.side + int(y)
	f.bins[bin] = append(f.bins[bin], place{x, y})
}

// count gives the plants in the square with the given side whose lower left
// corner is at the place.
func (f *field) count(at place, size float64) int {
	n, side := 0, float64(f.side)
	for i := int(at.x); i <= int(at.x+size); i++ {
		for j := int(at.y); j <= int(at.y+size); j++ {
			for _, q := range f.bins[(i%f.side)*f.side+j%f.side] {
				if wrap(q.x-at.x, side) < size && wrap(q.y-at.y, side) < size {
					n++
				}
			}
		}
	}
	return n
}

// mean is the exact mean of the counts: the plants of the field times the share
// of the field that the square covers.
func (p plan) mean(kind int, size float64) float64 {
	n := p.plants()
	if kind == 1 {
		n = p.families() * p.family
	}
	return float64(n) * size * size / float64(p.side*p.side)
}

// ratio is the exact variance of the counts divided by their mean, over all
// fields and all squares.
//
// The random field is a clumped field with one plant in each family. A family
// of m plants gives the ratio 1 + (m - 1) g g - m s. Here s is the share of the
// field under the square, and g is the chance, in one direction, that a sister
// of a plant in the square is in the square too.
//
// In the even field each cell gives a plant with the chance q, the share of the
// cell under the square. The variance is the sum of q (1 - q), and the ratio is
// 1 minus the mean of the sum of q q divided by the mean count.
func (p plan) ratio(kind int, size float64) float64 {
	share := size * size / float64(p.side*p.side)
	switch kind {
	case 0:
		return 1 - share
	case 1:
		z := size / (2 * p.spread)
		g := math.Erf(z) + math.Expm1(-z*z)/(z*math.SqrtPi)
		return 1 + float64(p.family-1)*g*g - float64(p.family)*share
	}
	s := size * float64(p.cells) / float64(p.side)
	t := s - 1.0/3
	if s < 1 {
		t = s*s - s*s*s/3
	}
	return 1 - t*t/(s*s)
}

// survey plants many fields of one kind and throws squares on each. For each
// field it gives the mean of (count - exact mean) squared. The mean of these
// numbers is the exact variance.
func (p plan) survey(rng *rand.Rand, kind int, size float64, fields, squares int) []float64 {
	list, m := make([]float64, fields), p.mean(kind, size)
	for i := range list {
		f := p.plant(rng, kind)
		for range squares {
			d := float64(f.count(place{rng.Float64() * float64(p.side), rng.Float64() * float64(p.side)}, size)) - m
			list[i] += d * d / float64(squares)
		}
	}
	return list
}

// poisson is the chance of n plants when the mean is m.
func poisson(n int, m float64) float64 {
	factorial, _ := math.Lgamma(float64(n) + 1)
	return math.Exp(float64(n)*math.Log(m) - m - factorial)
}

// moments gives the mean, and the variance with the divisor n - 1.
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

// fixed writes a length to the nearest millimetre.
func fixed(x float64) string { return strconv.FormatFloat(x, 'f', 3, 64) }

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
