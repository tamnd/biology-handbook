// Command vogel places the seeds of a flower head one after the other, each one
// a fixed angle further round than the last. It is the simulation of P1,
// Chapter 4, after the model of Vogel (1979).
//
//	go run ./P1/vogel -out P1/vogel/out
//
// Seed n stands at n times the angle, at the distance sqrt(n) from the centre.
// The square root gives each seed the same area. The program looks for the
// nearest neighbour of each seed and writes down the difference of the two
// numbers. A difference of 34 means that the eye joins each 34th seed to a line,
// so it sees 34 spirals.
//
// The golden angle is 180 (3 - sqrt 5) = 137.508 degrees. It divides a turn in
// the golden ratio, and no fraction gives it exactly. An angle that the reader
// chooses is a fraction p/q of a turn, in lowest terms. Seed n + q then stands
// on the same line from the centre as seed n, so there are q straight rows. The
// program calculates with the whole numbers p and q, with no rounding.
//
// It writes seeds.csv, spirals.csv, compare.csv (heads with other angles),
// angles.csv (how close the closest seeds are, for many angles) and
// summary.json. With no -out it prints a few lines.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/big"
	"os"
	"path/filepath"
	"slices"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "vogel:", err)
		os.Exit(1)
	}
}

// angle is the part of a turn from one seed to the next. With q above 0 it is
// the fraction p/q in lowest terms. With q = 0 it is the golden angle.
type angle struct{ p, q int64 }

var golden = angle{}

// goldenTurn is the golden angle as a part of a turn, 0.381966.
var goldenTurn = (3 - math.Sqrt(5)) / 2

// parse reads an angle: the word golden, a part of a turn such as 2/5, or
// degrees such as 137.5. Degrees become an exact fraction of 360.
func parse(s string) (angle, error) {
	if s == "golden" {
		return golden, nil
	}
	x, ok := new(big.Rat).SetString(s)
	if !ok || len(s) > 12 || strings.ContainsAny(s, "eEpPxX_") {
		return angle{}, fmt.Errorf("-angle %q is not golden, a part of a turn such as 2/5, or degrees such as 137.5", s)
	}
	if !strings.Contains(s, "/") {
		x.Quo(x, big.NewRat(360, 1))
	}
	if x.Sign() <= 0 || x.Cmp(big.NewRat(1, 1)) >= 0 {
		return angle{}, errors.New("-angle must be more than zero and less than a full turn")
	}
	return angle{x.Num().Int64(), x.Denom().Int64()}, nil
}

// part is the direction of seed n, as a part of a turn from 0 to 1.
func (a angle) part(n int) float64 {
	if a.q == 0 {
		return math.Mod(float64(n)*goldenTurn, 1)
	}
	return float64(int64(n)%a.q*a.p%a.q) / float64(a.q)
}

func (a angle) degrees() float64 {
	if a.q == 0 {
		return 360 * goldenTurn
	}
	return 360 * float64(a.p) / float64(a.q)
}

func (a angle) String() string {
	if a.q == 0 {
		return "the golden angle"
	}
	return fmt.Sprintf("%d/%d of a turn", a.p, a.q)
}

type point struct{ x, y float64 }

// head places the seeds 1 to n. Seed i is at the place i - 1 of the list.
func head(a angle, n int) []point {
	seeds := make([]point, n)
	for i := range seeds {
		sin, cos := math.Sincos(2 * math.Pi * a.part(i+1))
		r := math.Sqrt(float64(i + 1))
		seeds[i] = point{r * cos, r * sin}
	}
	return seeds
}

func distance(a, b point) float64 { return math.Hypot(a.x-b.x, a.y-b.y) }

// neighbour is a difference of two seed numbers with the distance to the closer
// of the two seeds that have it.
type neighbour struct {
	difference int
	distance   float64
}

// neighbours gives the two closest neighbours of seed n whose numbers have
// different differences to n. The seeds n - m and n + m belong to the same
// spiral, so the two answers are two sets of spirals. The program stops when
// the seeds further in or out are too far away.
func neighbours(seeds []point, n int) (first, second neighbour) {
	first.distance, second.distance = math.Inf(1), math.Inf(1)
	here := seeds[n-1]
	r := math.Sqrt(float64(n))
	for m := 1; ; m++ {
		inside, outside := n-m >= 1, n+m <= len(seeds)
		if inside && r-math.Sqrt(float64(n-m)) > second.distance {
			inside = false
		}
		if outside && math.Sqrt(float64(n+m))-r > second.distance {
			outside = false
		}
		if !inside && !outside {
			return first, second
		}
		d := math.Inf(1)
		if inside {
			d = distance(here, seeds[n-m-1])
		}
		if outside {
			d = min(d, distance(here, seeds[n+m-1]))
		}
		switch {
		case d < first.distance:
			first, second = neighbour{m, d}, first
		case d < second.distance:
			second = neighbour{m, d}
		}
	}
}

// drift is the angle from seed n to seed n + m, as a part of a turn from -0.5 to
// 0.5. Its sign says to which side the spirals of m turn, and zero is a
// straight row.
func (a angle) drift(m int) float64 {
	x := a.part(m)
	if x > 0.5 {
		x--
	}
	return x
}

// spiral counts how often a difference belongs to the nearest neighbour or to
// the second one, among the seeds of the outer half.
type spiral struct{ difference, nearest, second int }

// spirals looks at the outer half of the seeds and lists the differences, the
// most frequent first.
func spirals(seeds []point) []spiral {
	count := map[int]*spiral{}
	get := func(m int) *spiral {
		if count[m] == nil {
			count[m] = &spiral{difference: m}
		}
		return count[m]
	}
	for n := len(seeds)/2 + 1; n <= len(seeds); n++ {
		a, b := neighbours(seeds, n)
		get(a.difference).nearest++
		get(b.difference).second++
	}
	var list []spiral
	for _, s := range count {
		list = append(list, *s)
	}
	slices.SortFunc(list, func(a, b spiral) int {
		if a.nearest != b.nearest {
			return b.nearest - a.nearest
		}
		if a.second != b.second {
			return b.second - a.second
		}
		return a.difference - b.difference
	})
	return list
}

// closest is the smallest distance between two seeds of the head. In a
// honeycomb in which each seed has the area pi it would be 1.905.
func closest(seeds []point) float64 {
	best := math.Inf(1)
	for n := 1; n <= len(seeds); n++ {
		a, _ := neighbours(seeds, n)
		best = min(best, a.distance)
	}
	return best
}

// honeycomb is the distance of neighbours when each seed has the area pi and
// six neighbours at the same distance.
var honeycomb = math.Sqrt(2 * math.Pi / math.Sqrt(3))

func isFibonacci(m int) bool {
	a, b := 1, 2
	for a < m {
		a, b = b, a+b
	}
	return a == m
}

// compared are the other angles of compare.csv.
var compared = []string{"golden", "137", "138", "2/5", "1/4"}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("vogel", flag.ContinueOnError)
	fs.SetOutput(w)
	which := fs.String("angle", "golden", "the angle from one seed to the next: golden, a part of a turn such as 2/5, or degrees such as 137.5")
	n := fs.Int("seeds", 500, "the number of seeds, from 20 to 20000")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a few lines")
	if err := fs.Parse(args); err != nil {
		return err
	}
	a, err := parse(*which)
	if err != nil {
		return err
	}
	if *n < 20 || *n > 20000 {
		return errors.New("-seeds must be from 20 to 20000")
	}
	seeds := head(a, *n)
	list := spirals(seeds)
	near := closest(seeds)
	all := true
	for _, s := range list {
		all = all && (s.nearest == 0 || isFibonacci(s.difference))
	}

	if *out == "" {
		fmt.Fprintf(w, "%d seeds, each one %.6g degrees further round than the last (%s).\n", *n, a.degrees(), a)
		var words []string
		for _, s := range list {
			if s.nearest > 0 {
				words = append(words, fmt.Sprintf("%d (%d seeds)", s.difference, s.nearest))
			}
		}
		if len(words) > 6 {
			words = append(words[:6], fmt.Sprintf("and %d more", len(words)-6))
		}
		word := "not all of them are Fibonacci numbers"
		if all {
			word = "all of them are Fibonacci numbers"
		}
		fmt.Fprintf(w, "In the outer half, the number of a seed and that of its nearest neighbour differ by %s; %s.\n", strings.Join(words, ", "), word)
		fmt.Fprintf(w, "The two closest seeds of the head are %.3g apart; in a perfect honeycomb it would be %.4g.\n", near, honeycomb)
		if a.q > 0 && a.q < int64(*n) {
			fmt.Fprintf(w, "Seed n and seed n + %d stand on one line from the centre: there are %d straight rows.\n", a.q, a.q)
		}
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated: go run ./P1/vogel -angle %s -seeds %d -out P1/vogel/out\n", *which, *n)
	table := [][]string{{"number", "angle_deg", "radius", "x", "y", "nearest_difference", "nearest_distance", "second_difference", "second_distance"}}
	for i, s := range seeds {
		first, second := neighbours(seeds, i+1)
		table = append(table, []string{strconv.Itoa(i + 1), num(360 * a.part(i+1)), num(math.Sqrt(float64(i + 1))), num(s.x), num(s.y),
			strconv.Itoa(first.difference), num(first.distance), strconv.Itoa(second.difference), num(second.distance)})
	}
	arms := [][]string{{"difference", "is_fibonacci", "seeds_with_it_nearest", "seeds_with_it_second", "drift_deg"}}
	for _, s := range list {
		fib := "0"
		if isFibonacci(s.difference) {
			fib = "1"
		}
		arms = append(arms, []string{strconv.Itoa(s.difference), fib, strconv.Itoa(s.nearest), strconv.Itoa(s.second), num(360 * a.drift(s.difference))})
	}
	others := [][]string{{"head", "angle_deg", "number", "x", "y"}}
	apart := map[string]float64{}
	for _, name := range compared {
		b, err := parse(name)
		if err != nil {
			return err
		}
		h := head(b, *n)
		apart[name] = round(closest(h))
		for i, s := range h {
			others = append(others, []string{name, num(b.degrees()), strconv.Itoa(i + 1), num(s.x), num(s.y)})
		}
	}
	// The angles from 0.25 to 180 degrees, and the golden angle in its place. An
	// angle above 180 gives the mirror image of one below.
	many := [][]string{{"angle_deg", "closest_distance"}}
	best, bestAngle, done := 0.0, 0.0, false
	for k := int64(1); k <= 720; k++ {
		b := lowest(k, 1440)
		if !done && b.degrees() > golden.degrees() {
			many = append(many, []string{num(golden.degrees()), num(closest(head(golden, *n)))})
			done = true
		}
		d := closest(head(b, *n))
		if d > best {
			best, bestAngle = d, b.degrees()
		}
		many = append(many, []string{num(b.degrees()), num(d)})
	}
	for name, rows := range map[string][][]string{"seeds.csv": table, "spirals.csv": arms, "compare.csv": others, "angles.csv": many} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	nearest := map[string]int{}
	for _, s := range list {
		if s.nearest > 0 {
			nearest[strconv.Itoa(s.difference)] = s.nearest
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "seeds": *n, "angle_deg": a.degrees(), "outer_seeds": *n - *n/2,
		"nearest_differences_in_the_outer_half": nearest, "nearest_differences_are_fibonacci_numbers": all,
		"closest_distance": round(near), "honeycomb_distance": round(honeycomb), "closest_distance_of_other_angles": apart,
		"best_of_720_quarter_degrees": bestAngle, "closest_distance_at_that_angle": round(best),
	})
}

// lowest is the fraction p/q of a turn in lowest terms.
func lowest(p, q int64) angle {
	x := big.NewRat(p, q)
	return angle{x.Num().Int64(), x.Denom().Int64()}
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

// num writes a number with six significant digits. A value below 1e-12 is the
// rounding of a zero.
func num(x float64) string {
	if math.Abs(x) < 1e-12 {
		x = 0
	}
	return strconv.FormatFloat(x, 'g', 6, 64)
}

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
