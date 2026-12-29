// Command sample compares two plans for a study with two groups of invented
// mice, one of them treated. It is the simulation of F11, Chapter 8.
//
//	go run ./F11/sample -out F11/sample/out
//
// In the first plan all mice are independent. In the second plan each treated
// mouse has a partner from the same litter in the other group, and the values
// of two litter mates have the correlation r. With variance v and n mice in
// each group, the variance of the difference of the two means is
//
//	2v/n for independent mice and 2v(1 - r)/n for partners.
//
// So partners need only 1 - r times as many mice for the same precision. The
// program draws many studies and compares the variance with these formulas.
// Then it works out the chance to find a true effect of one standard deviation
// for small and large groups, with Student's t test at 5 in 100.
//
// It writes variance.csv, chance.csv, result.txt and summary.json. With no
// -out it prints the result as text.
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
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "sample:", err)
		os.Exit(1)
	}
}

const fewPairs = 5 // the small study that shows the price of few pairs

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("sample", flag.ContinueOnError)
	fs.SetOutput(w)
	mice := fs.Int("mice", 40, "the number of mice in each group of the plan with independent mice")
	r := fs.String("r", "0.6", "the correlation between two litter mates, from 0 to 0.95")
	effect := fs.Float64("effect", 1, "the true effect of the treatment, in standard deviations")
	studies := fs.Int("studies", 100000, "the number of studies that are drawn for each plan")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	corr, ok := parseCorrelation(*r)
	switch {
	case !ok:
		return errors.New("-r must be from 0 to 0.95, with at most four decimals")
	case *mice < 2 || *mice > 1000:
		return errors.New("-mice must be from 2 to 1000")
	case !(*effect >= 0.1 && *effect <= 5):
		return errors.New("-effect must be from 0.1 to 5")
	case *studies < 100 || *studies > 1000000:
		return errors.New("-studies must be from 100 to 1000000")
	}

	n, rho := *mice, toFloat(corr)
	rng := rand.New(rand.NewPCG(*seed, 1))
	bound := 4 * math.Sqrt(2/float64(*studies-1)) // four standard errors of a variance, as a share of it
	var text strings.Builder
	fmt.Fprintf(&text, "Two groups of invented mice, one treated. The values of the mice have variance 1 in each group.\n")
	fmt.Fprintf(&text, "Plan with independent mice: %d in each group.\n", n)
	fmt.Fprintf(&text, "Plan with partners, correlation %s between litter mates: %d in each group.\n\n", short(rho), partnersNeeded(n, corr))

	fmt.Fprintf(&text, "The variance of the difference of the means, with %d mice in each group and %s studies in each row:\n\n", n, thousands(*studies))
	fmt.Fprintf(&text, "%-12s  %4s  %8s  %8s  %18s\n", "plan", "r", "formula", "drawn", "partners needed")
	table := [][]string{{"plan", "r", "variance_formula", "variance_drawn", "mice_needed_in_each_group"}}
	largest := 0.0
	row := func(plan string, c *big.Rat, formula, drawn float64, needed int) {
		largest = max(largest, math.Abs(drawn/formula-1))
		fmt.Fprintf(&text, "%-12s  %4s  %8.5f  %8.5f  %18d\n", plan, short(toFloat(c)), formula, drawn, needed)
		table = append(table, []string{plan, short(toFloat(c)), num(formula), num(drawn), strconv.Itoa(needed)})
	}
	row("independent", new(big.Rat), varianceIndependent(n), spread(*studies, func() float64 { return drawIndependent(rng, n, *effect) }), n)
	for _, tenths := range []int64{0, 2, 4, 6, 8} {
		c := big.NewRat(tenths, 10)
		x := toFloat(c)
		row("partners", c, variancePartners(n, x), spread(*studies, func() float64 { return drawPartners(rng, n, x, *effect) }), partnersNeeded(n, c))
	}
	fmt.Fprintf(&text, "\nThe largest distance from the formula is %.1f percent. Chance permits %.1f percent (four standard errors).\n", 100*largest, 100*bound)

	fmt.Fprintf(&text, "\nThe chance to find a true effect of %s times the standard deviation, with a t test at 5 in 100:\n\n", short(*effect))
	fmt.Fprintf(&text, "%18s  %14s  %18s\n", "mice in each group", "independent", "partners, r = "+short(rho))
	chances := [][]string{{"mice_in_each_group", "chance_independent", "chance_partners", "r"}}
	for _, m := range []int{4, 8, 16, 32} {
		a, b := chanceIndependent(m, *effect), chancePartners(m, rho, *effect)
		fmt.Fprintf(&text, "%18d  %14s  %18s\n", m, inHundred(a), inHundred(b))
		chances = append(chances, []string{strconv.Itoa(m), num(a), num(b), short(rho)})
	}
	text.WriteString("\nA plan with too few mice will probably miss the effect. Then all its mice were used for nothing.\n")

	// The same precision for fewPairs pairs, rounded down to whole mice.
	alike := independentAlike(fewPairs, corr)
	pairsChance, alikeChance := chancePartners(fewPairs, rho, *effect), chanceIndependent(alike, *effect)
	enough := pairsFor(alikeChance, rho, *effect)
	fmt.Fprintf(&text, "\nThe price of few pairs, for r = %s:\n", short(rho))
	fmt.Fprintf(&text, "By the formula %d pairs are as precise as %s independent mice in each group.\n", fewPairs, short(fewPairs/(1-rho)))
	fmt.Fprintf(&text, "But the test must learn the spread from %d differences (%d degrees of freedom), and from 2 x %d mice (%d degrees of freedom).\n", fewPairs, fewPairs-1, alike, 2*alike-2)
	fmt.Fprintf(&text, "The chance to find the effect is %s with %d pairs, and %s with %d independent mice in each group.\n", inHundred(pairsChance), fewPairs, inHundred(alikeChance), alike)
	fmt.Fprintf(&text, "It takes %d pairs to do as well. So with few pairs the saving is smaller than the formula says.\n", enough)
	inPlan := pairsFor(chanceIndependent(n, *effect), rho, *effect)
	fmt.Fprintf(&text, "To do as well as the plan with %d independent mice in each group it takes %d pairs, and the formula says %d.\n", n, inPlan, partnersNeeded(n, corr))
	text.WriteString("\nNobody knows r before the study. With r = 0 partners save nothing.\n")
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F11/sample -mice %d -r %s -effect %g -studies %d -seed %d -out F11/sample/out\n", n, *r, *effect, *studies, *seed)
	if err := writeCSV(filepath.Join(*out, "variance.csv"), command, table); err != nil {
		return err
	}
	if err := writeCSV(filepath.Join(*out, "chance.csv"), command, chances); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "mice_independent": n, "r": *r, "mice_partners": partnersNeeded(n, corr), "effect": *effect, "studies": *studies, "seed": *seed,
		"largest_distance_percent": num(100 * largest), "four_standard_errors_percent": num(100 * bound),
		"few_pairs": fewPairs, "chance_few_pairs": num(pairsChance), "independent_mice_as_precise": alike, "chance_independent_mice_as_precise": num(alikeChance), "pairs_for_the_same_chance": enough, "pairs_for_the_chance_of_the_plan": inPlan,
	})
}

// parseCorrelation reads r as an exact fraction, so that 40 x (1 - 0.6) is 16
// and not a little more.
func parseCorrelation(s string) (*big.Rat, bool) {
	if len(s) > 6 || strings.Trim(s, "0123456789.") != "" {
		return nil, false
	}
	r, ok := new(big.Rat).SetString(s)
	return r, ok && r.Cmp(big.NewRat(95, 100)) <= 0
}

func toFloat(r *big.Rat) float64 {
	x, _ := r.Float64()
	return x
}

// partnersNeeded is n(1 - r), rounded up to whole mice, and at least 2.
func partnersNeeded(n int, r *big.Rat) int {
	x := new(big.Rat).Sub(big.NewRat(1, 1), r)
	x.Mul(x, big.NewRat(int64(n), 1))
	up := new(big.Int).Add(x.Num(), new(big.Int).Sub(x.Denom(), big.NewInt(1)))
	return max(2, int(up.Quo(up, x.Denom()).Int64()))
}

// independentAlike is pairs/(1 - r), rounded down: so many independent mice in
// each group are about as precise as the pairs.
func independentAlike(pairs int, r *big.Rat) int {
	x := new(big.Rat).Quo(big.NewRat(int64(pairs), 1), new(big.Rat).Sub(big.NewRat(1, 1), r))
	return int(new(big.Int).Quo(x.Num(), x.Denom()).Int64())
}

func varianceIndependent(n int) float64         { return 2 / float64(n) }
func variancePartners(n int, r float64) float64 { return 2 * (1 - r) / float64(n) }

// pair draws two litter mates. Each value has a part that the litter shares
// and a part of its own, so it has variance 1, and the two have correlation r.
func pair(rng *rand.Rand, r float64) (float64, float64) {
	litter := math.Sqrt(r) * rng.NormFloat64()
	own := math.Sqrt(1 - r)
	return litter + own*rng.NormFloat64(), litter + own*rng.NormFloat64()
}

// drawIndependent plays one study with n independent mice in each group and
// gives the difference of the two means.
func drawIndependent(rng *rand.Rand, n int, effect float64) float64 {
	sum := 0.0
	for range n {
		sum += effect + rng.NormFloat64() - rng.NormFloat64()
	}
	return sum / float64(n)
}

// drawPartners plays one study with n pairs of litter mates.
func drawPartners(rng *rand.Rand, n int, r, effect float64) float64 {
	sum := 0.0
	for range n {
		treated, other := pair(rng, r)
		sum += effect + treated - other
	}
	return sum / float64(n)
}

// spread is the variance of a number over many studies.
func spread(studies int, study func() float64) float64 {
	mean, squares := 0.0, 0.0
	for i := range studies {
		x := study()
		d := x - mean
		mean += d / float64(i+1)
		squares += d * (x - mean)
	}
	return squares / float64(studies-1)
}

// chanceIndependent is the chance that the t test for two independent groups
// finds the effect. It has 2n - 2 degrees of freedom.
func chanceIndependent(n int, effect float64) float64 {
	return findChance(2*n-2, effect/math.Sqrt(varianceIndependent(n)))
}

// chancePartners is the same for the t test on the n differences of the pairs.
// It has n - 1 degrees of freedom.
func chancePartners(n int, r, effect float64) float64 {
	return findChance(n-1, effect/math.Sqrt(variancePartners(n, r)))
}

// pairsFor is the smallest number of pairs that find the effect with this
// chance or a better one.
func pairsFor(chance, r, effect float64) int {
	n := 2
	for chancePartners(n, r, effect) < chance && n < 10000 {
		n++
	}
	return n
}

// findChance is the chance that |t| is above its limit of 5 in 100, when the
// true effect is so many standard errors. The test divides the difference by a
// standard error that it has estimated. The estimate is s times the true one,
// so for each s the chance follows from the normal curve, and the program adds
// up over all s.
func findChance(df int, effect float64) float64 {
	limit := tLimit(df)
	return overSpread(df, func(s float64) float64 {
		return normalBelow(effect-limit*s) + normalBelow(-effect-limit*s)
	})
}

// tLimit is the limit that |t| passes 5 times in 100 when there is no effect.
func tLimit(df int) float64 {
	low, high := 0.0, 100.0
	for range 45 {
		middle := (low + high) / 2
		if overSpread(df, func(s float64) float64 { return 2 * normalBelow(-middle*s) }) > 0.05 {
			low = middle
		} else {
			high = middle
		}
	}
	return (low + high) / 2
}

// normalBelow is the chance that a standard normal number is below x.
func normalBelow(x float64) float64 { return math.Erfc(-x/math.Sqrt2) / 2 }

// overSpread takes the mean of f(s) over all values of s, by Simpson's rule.
// Here s^2 is a chi-square number divided by its degrees of freedom.
func overSpread(df int, f func(float64) float64) float64 {
	const steps = 2000
	k := float64(df)
	gamma, _ := math.Lgamma(k / 2)
	start := math.Ln2 + k/2*math.Log(k/2) - gamma
	end := 1 + 9/math.Sqrt(2*k) // s has a spread of about 1/sqrt(2k) around 1
	h := end / steps
	sum := 0.0
	for i := 0; i <= steps; i++ {
		s := float64(i) * h
		density := 0.0
		if s > 0 {
			density = math.Exp(start + (k-1)*math.Log(s) - k*s*s/2)
		} else if df == 1 {
			density = math.Exp(start)
		}
		weight := 2.0
		switch {
		case i == 0 || i == steps:
			weight = 1
		case i%2 == 1:
			weight = 4
		}
		sum += weight * density * f(s)
	}
	return sum * h / 3
}

// inHundred writes a chance as a number of 100. A chance below 1 is never
// written as 100 in 100.
func inHundred(p float64) string {
	if p > 0.995 {
		return "over 99 in 100"
	}
	return fmt.Sprintf("%.0f in 100", 100*p)
}

func thousands(n int) string {
	s := strconv.Itoa(n)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
}

// short writes a number with at most three significant digits.
func short(x float64) string { return strconv.FormatFloat(x, 'g', 3, 64) }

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
