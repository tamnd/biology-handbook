// Command decay-clock lets the parent atoms of a crystal decay one by one and
// reads the age of the crystal from the atoms. It is a simulation of E4,
// Chapter 1.
//
//	go run ./E4/decay-clock -out E4/decay-clock/out
//
// A crystal starts with parent atoms and no daughter atoms. Chance picks the
// moment of each decay. With P parent atoms left, the next decay comes after a
// random wait with the mean 1/(lambda P), where lambda = ln 2 / half-life. The
// age follows from the numbers of daughter and parent atoms, D and P:
//
//	t = ln(1 + D/P)/lambda
//
// So D = P gives one half-life. The program follows one crystal, and then it
// makes many crystals of one true age and compares the spread of their ages with
// the exact spread. The parent atoms that are left follow the binomial
// distribution, so that spread is a sum with no chance in it.
//
// It writes one.csv (one crystal through time), ages.csv (the ages of many
// crystals), sizes.csv (the spread for crystals of four sizes) and summary.json.
// With no -out it prints the tables only.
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
		fmt.Fprintln(os.Stderr, "decay-clock:", err)
		os.Exit(1)
	}
}

// clock holds the numbers of a crystal. Times are in million years.
type clock struct {
	atoms int     // the parent atoms at the start
	half  float64 // the half-life
	lost  float64 // the share of the daughter atoms that leaves the crystal before it is measured
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("decay-clock", flag.ContinueOnError)
	fs.SetOutput(w)
	atoms := fs.Int("atoms", 1000, "the parent atoms in the crystal at the start, an even number")
	half := fs.Float64("half", 4468, "the half-life, in million years (4468 is uranium-238)")
	trueAge := fs.Float64("age", 3000, "the true age of the crystals, in million years")
	crystals := fs.Int("crystals", 2000, "the number of crystals of that age")
	lost := fs.Float64("lost", 0, "the share of the daughter atoms that leaves the crystal, from 0 to 0.9")
	seed := fs.Uint64("seed", 1, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints its tables only")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *atoms < 2 || *atoms > 1000000 || *atoms%2 != 0:
		return errors.New("-atoms must be an even number from 2 to 1,000,000")
	case !(*half >= 0.001 && *half <= 1e9):
		return errors.New("-half must be from 0.001 to 1,000,000,000")
	case !(*trueAge > 0 && *trueAge <= 5**half):
		return errors.New("-age must be above 0 and at most 5 half-lives")
	case *crystals < 2 || *crystals > 100000 || *crystals**atoms > 200000000:
		return errors.New("-crystals must be from 2 to 100,000, with at most 200,000,000 atoms in all of them")
	case !(*lost >= 0 && *lost <= 0.9):
		return errors.New("-lost must be from 0 to 0.9")
	}
	c, age := clock{*atoms, *half, *lost}, *trueAge

	fmt.Fprintf(w, "A crystal starts with %s parent atoms and no daughter atoms. The half-life is %s million years.\n", whole(float64(c.atoms)), whole(c.half))
	if c.lost > 0 {
		fmt.Fprintf(w, "The crystal loses %g percent of its daughter atoms before it is measured.\n", 100*c.lost)
	}
	fmt.Fprintf(w, "\nOne crystal, atom by atom (times in million years):\n%10s %9s %9s %9s %16s\n", "true age", "parent", "daughter", "D/P", "age from atoms")
	times := c.decays(rand.New(rand.NewPCG(*seed, 1)))
	one := [][]string{{"true_age", "parent", "daughter", "parent_expected", "daughter_over_parent", "age_from_atoms"}}
	for i := range 41 {
		t := float64(i) * c.half / 20
		parent := c.atoms - before(times, t)
		row := []string{num(t), strconv.Itoa(parent), num(c.daughters(parent)), num(float64(c.atoms) * math.Exp(-c.lambda()*t)), "", ""}
		if parent > 0 {
			row[4], row[5] = num(c.daughters(parent)/float64(parent)), num(c.measured(parent))
		}
		one = append(one, row)
		if i%5 == 0 {
			if parent > 0 {
				fmt.Fprintf(w, "%10s %9s %9s %9.3f %16s\n", whole(t), whole(float64(parent)), whole(c.daughters(parent)), c.daughters(parent)/float64(parent), whole(c.measured(parent)))
			} else {
				fmt.Fprintf(w, "%10s %9d %9s %9s %16s\n", whole(t), 0, whole(c.daughters(0)), "none", "none")
			}
		}
	}
	middle := times[c.atoms/2-1]
	fmt.Fprintf(w, "Half of the parent atoms were gone after %s million years. The atoms then say %s.\n", whole(middle), whole(c.measured(c.atoms/2)))

	rng := rand.New(rand.NewPCG(*seed, 2))
	left := make([]int, *crystals)
	for i := range left {
		left[i] = c.left(rng, age)
	}
	mean, sd, none := c.spread(left)
	exactMean, exactSD := c.exact(age)
	fmt.Fprintf(w, "\n%s crystals with the true age %s: mean age %s, standard deviation %s (exact %s and %s).\n", whole(float64(*crystals)), whole(age), whole(mean), whole(sd), whole(exactMean), whole(exactSD))
	near := 0
	for _, p := range left {
		if p > 0 && math.Abs(c.measured(p)-age) <= 0.05*age {
			near++
		}
	}
	fmt.Fprintf(w, "%s of them give an age within 5 percent of the true age.\n", whole(float64(near)))
	if none > 0 {
		fmt.Fprintf(w, "%s of them have no parent atom left and give no age. The mean leaves them out.\n", whole(float64(none)))
	}

	fmt.Fprintf(w, "\nLarger crystals keep better time (true age %s):\n%10s %14s %14s %18s\n", whole(age), "atoms", "spread", "exact spread", "percent of the age")
	sizes := [][]string{{"atoms", "simulated_spread", "exact_spread", "spread_by_the_short_formula", "exact_percent_of_age", "crystals_with_no_age"}}
	for i, n := range []int{10, 100, 1000, 10000} {
		d := clock{n, c.half, c.lost}
		r := rand.New(rand.NewPCG(*seed, uint64(3+i)))
		list := make([]int, 2000)
		for j := range list {
			list[j] = d.left(r, age)
		}
		_, got, empty := d.spread(list)
		_, want := d.exact(age)
		sizes = append(sizes, []string{strconv.Itoa(n), num(got), num(want), num(d.short(age)), num(100 * want / age), strconv.Itoa(empty)})
		fmt.Fprintf(w, "%10s %14s %14s %18.1f\n", whole(float64(n)), whole(got), whole(want), 100*want/age)
	}
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated, times in million years: go run ./E4/decay-clock -atoms %d -half %g -age %g -crystals %d -lost %g -seed %d -out E4/decay-clock/out\n", c.atoms, c.half, age, *crystals, c.lost, *seed)
	ages := [][]string{{"parent", "age_from_atoms", "crystals", "crystals_expected"}}
	tally := map[int]int{}
	low, high := c.atoms, 0
	for _, p := range left {
		tally[p]++
		low, high = min(low, p), max(high, p)
	}
	for p := max(low, 1); p <= high; p++ {
		ages = append(ages, []string{strconv.Itoa(p), num(c.measured(p)), strconv.Itoa(tally[p]), num(float64(*crystals) * c.chance(p, age))})
	}
	for name, rows := range map[string][][]string{"one.csv": one, "ages.csv": ages, "sizes.csv": sizes} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "seed": *seed, "atoms": c.atoms, "half_life": c.half, "true_age": age, "crystals": *crystals, "share_lost": c.lost,
		"half_gone_at": round(middle), "age_from_equal_atoms": round(c.measured(c.atoms / 2)),
		"mean_age": round(mean), "exact_mean_age": round(exactMean), "spread": round(sd), "exact_spread": round(exactSD),
		"crystals_within_5_percent": near, "crystals_with_no_age": none,
	})
}

func (c clock) lambda() float64 { return math.Ln2 / c.half }

// age is the formula of the chapter, with the ratio D/P.
func (c clock) age(ratio float64) float64 { return math.Log1p(ratio) / c.lambda() }

// daughters is the number of daughter atoms in the crystal when this number of
// parent atoms is left.
func (c clock) daughters(parent int) float64 { return float64(c.atoms-parent) * (1 - c.lost) }

// measured is the age that the atoms of the crystal give.
func (c clock) measured(parent int) float64 { return c.age(c.daughters(parent) / float64(parent)) }

// decays gives the moments of all decays, the first one first.
func (c clock) decays(rng *rand.Rand) []float64 {
	times, t := make([]float64, c.atoms), 0.0
	for i := range times {
		t += rng.ExpFloat64() / (c.lambda() * float64(c.atoms-i))
		times[i] = t
	}
	return times
}

// before counts the decays up to the time t.
func before(times []float64, t float64) int {
	return sort.Search(len(times), func(i int) bool { return times[i] > t })
}

// left lets the atoms decay one by one and gives the parent atoms that are left
// at the time t.
func (c clock) left(rng *rand.Rand, t float64) int {
	n := c.atoms
	for n > 0 {
		if t -= rng.ExpFloat64() / (c.lambda() * float64(n)); t < 0 {
			break
		}
		n--
	}
	return n
}

// spread gives the mean and the standard deviation of the ages, and the number
// of crystals with no parent atom left. Those crystals have no age.
func (c clock) spread(left []int) (mean, sd float64, none int) {
	n := 0.0
	for _, p := range left {
		if p == 0 {
			none++
			continue
		}
		n++
		mean += c.measured(p)
	}
	mean /= n
	for _, p := range left {
		if p > 0 {
			sd += (c.measured(p) - mean) * (c.measured(p) - mean)
		}
	}
	return mean, math.Sqrt(sd / (n - 1)), none
}

// chance is the binomial chance that exactly this number of parent atoms is left
// at the time t. Each atom is left with the chance e^(-lambda t).
func (c clock) chance(parent int, t float64) float64 {
	n, k := float64(c.atoms), float64(parent)
	a, _ := math.Lgamma(n + 1)
	b, _ := math.Lgamma(k + 1)
	d, _ := math.Lgamma(n - k + 1)
	return math.Exp(a - b - d - k*c.lambda()*t + (n-k)*math.Log(-math.Expm1(-c.lambda()*t)))
}

// exact gives the mean and the standard deviation of the age over all crystals
// with at least one parent atom left, as a sum over the binomial distribution.
func (c clock) exact(t float64) (mean, sd float64) {
	all, squares := 0.0, 0.0
	for p := 1; p <= c.atoms; p++ {
		q, x := c.chance(p, t), c.measured(p)-t
		all += q
		mean += q * x
		squares += q * x * x
	}
	mean /= all
	return t + mean, math.Sqrt(max(0, squares/all-mean*mean))
}

// short is the usual short formula for the spread in a large crystal. With no
// loss it is sqrt((e^(lambda t) - 1)/atoms)/lambda.
func (c clock) short(t float64) float64 {
	p := math.Exp(-c.lambda() * t)
	slope := (1 - c.lost) / (p * p) / (1 + (1-c.lost)*(1/p-1))
	return slope * math.Sqrt(p*(1-p)/float64(c.atoms)) / c.lambda()
}

// whole writes a number with no decimals and with a comma between thousands.
func whole(x float64) string {
	s := strconv.FormatFloat(math.Abs(x), 'f', 0, 64)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	if x < 0 && s != "0" {
		s = "-" + s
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
