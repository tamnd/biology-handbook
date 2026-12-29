// Command screen gives a screening test to many invented people and counts who
// is found, who is missed and who is alarmed for nothing. It is the simulation
// of F11, Chapter 4.
//
//	go run ./F11/screen -out F11/screen/out
//
// Of 100 people a few have a condition: they are affected. The test finds a
// share of the affected people (the sensitivity) and gives a clear result to a
// share of the others (the specificity). The program first works out the four
// counts with fractions, then draws one crowd by chance. A table shows how the
// share of true positives among all positives rises with the share of affected
// people. The condition, the test and the people are invented.
//
// With -second, all people with a positive result have a second test that is
// independent of the first. In real life two tests are often not independent.
//
// The program writes counts.csv, table.csv, result.txt and summary.json. With
// no -out it prints the result as text.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math/big"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "screen:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("screen", flag.ContinueOnError)
	fs.SetOutput(w)
	people := fs.Int64("people", 100000, "the number of people who are tested")
	affected := fs.String("affected", "1", "of 100 people, how many are affected; 0.1 is one in a thousand")
	sensitivity := fs.String("sensitivity", "90", "of 100 affected people, how many get a positive result")
	specificity := fs.String("specificity", "95", "of 100 people who are not affected, how many get a negative result")
	second := fs.Bool("second", false, "give all people with a positive result a second, independent test")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	p, okP := percent(*affected)
	s, okS := percent(*sensitivity)
	c, okC := percent(*specificity)
	switch {
	case *people < 1 || *people > 10000000:
		return errors.New("-people must be from 1 to 10000000")
	case !okP || p.Sign() == 0 || p.Cmp(one()) == 0:
		return errors.New("-affected must be above 0 and below 100, with at most four decimals")
	case !okS || s.Sign() == 0:
		return errors.New("-sensitivity must be above 0 and at most 100, with at most four decimals")
	case !okC:
		return errors.New("-specificity must be from 0 to 100, with at most four decimals")
	}

	rounds := 1
	if *second {
		rounds = 2
	}
	want := expected(*people, p, s, c, rounds)
	got := draw(rand.New(rand.NewPCG(*seed, 1)), *people, p, s, c, rounds)

	var text strings.Builder
	fmt.Fprintf(&text, "%s invented people. %s of 100 are affected.\nThe test finds %s of 100 affected people, and it clears %s of 100 of the others.\n", thousands(*people), hundred(p), hundred(s), hundred(c))
	if *second {
		text.WriteString("All people with a positive result have a second test. \"Positive\" below means positive in both tests.\nThe second test is independent of the first. In real life two tests are often not independent.\n")
	}
	fmt.Fprintf(&text, "\n%-38s %10s %14s\n", "", "expected", "in one run")
	counts := [][]string{{"result", "expected", "in_one_run"}}
	for i, name := range []string{"affected, positive (true positive)", "not affected, positive (false positive)", "affected, negative (missed)", "not affected, negative (correct)"} {
		fmt.Fprintf(&text, "%-38s %10s %14s\n", name, whole(want[i]), thousands(got[i]))
		counts = append(counts, []string{name, num(want[i]), strconv.FormatInt(got[i], 10)})
	}
	share := trueShare(p, s, c, rounds)
	fmt.Fprintf(&text, "\nOf all positive results, this share is true: %s, about %s of 100.\n", share.RatString(), hundredths(share))
	inRun := "none is positive"
	if positives := got[truePositive] + got[falsePositive]; positives > 0 {
		r := big.NewRat(got[truePositive], positives)
		inRun = hundredths(r)
		fmt.Fprintf(&text, "In the run it is %s of %s, or %s of 100.\n", thousands(got[truePositive]), thousands(positives), inRun)
	} else {
		text.WriteString("In the run nobody has a positive result.\n")
	}

	text.WriteString("\nThe same test in other groups of people:\n\n    affected, of 100    true, of 100 positive results\n")
	table := [][]string{{"affected_percent", "true_percent_of_positives", "exact"}}
	for _, a := range []string{"0.1", "1", "10", "50"} {
		q, _ := percent(a)
		r := trueShare(q, s, c, rounds)
		fmt.Fprintf(&text, "    %16s    %29s\n", a, hundredths(r))
		table = append(table, []string{a, num(new(big.Rat).Mul(r, big.NewRat(100, 1))), r.RatString()})
	}
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F11/screen -people %d -affected %s -sensitivity %s -specificity %s -second=%t -seed %d -out F11/screen/out\n", *people, *affected, *sensitivity, *specificity, *second, *seed)
	if err := writeCSV(filepath.Join(*out, "counts.csv"), command, counts); err != nil {
		return err
	}
	if err := writeCSV(filepath.Join(*out, "table.csv"), command, table); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "people": *people, "affected_percent": *affected, "sensitivity_percent": *sensitivity, "specificity_percent": *specificity, "second_test": *second, "seed": *seed,
		"true_share_of_positives": share.RatString(), "true_of_100_positives": hundredths(share), "true_of_100_positives_in_the_run": inRun,
	})
}

// The four counts of a screening test, in the order of the output.
const (
	truePositive = iota
	falsePositive
	missed
	correctNegative
)

// percent reads a number of 100 as an exact share, with at most four decimals.
func percent(s string) (*big.Rat, bool) {
	if len(s) > 10 || strings.Trim(s, "0123456789.") != "" {
		return nil, false
	}
	x, ok := new(big.Rat).SetString(s)
	if !ok {
		return nil, false
	}
	x.Quo(x, big.NewRat(100, 1))
	return x, x.Cmp(one()) <= 0 && new(big.Rat).Mul(x, big.NewRat(1000000, 1)).IsInt()
}

func one() *big.Rat { return big.NewRat(1, 1) }

func less(x *big.Rat) *big.Rat { return new(big.Rat).Sub(one(), x) }

func times(xs ...*big.Rat) *big.Rat {
	product := one()
	for _, x := range xs {
		product.Mul(product, x)
	}
	return product
}

// positiveInAll is the chance of a positive result in each of the tests.
func positiveInAll(chance *big.Rat, tests int) *big.Rat {
	product := one()
	for range tests {
		product.Mul(product, chance)
	}
	return product
}

// expected gives the four counts that one expects, as exact fractions.
func expected(people int64, p, s, c *big.Rat, tests int) [4]*big.Rat {
	n := new(big.Rat).SetInt64(people)
	found, alarmed := positiveInAll(s, tests), positiveInAll(less(c), tests)
	return [4]*big.Rat{
		times(n, p, found),
		times(n, less(p), alarmed),
		times(n, p, less(found)),
		times(n, less(p), less(alarmed)),
	}
}

// trueShare is the share of true positives among all positives:
// sp/(sp + (1 - c)(1 - p)) for one test.
func trueShare(p, s, c *big.Rat, tests int) *big.Rat {
	found := times(p, positiveInAll(s, tests))
	alarmed := times(less(p), positiveInAll(less(c), tests))
	return new(big.Rat).Quo(found, new(big.Rat).Add(found, alarmed))
}

// draw makes the people one by one and tests each of them. Only a person with
// a positive result has the next test.
func draw(rng *rand.Rand, people int64, p, s, c *big.Rat, tests int) [4]int64 {
	var counts [4]int64
	falseAlarm := less(c)
	for range people {
		affected := happens(rng, p)
		chance := falseAlarm
		if affected {
			chance = s
		}
		positive := true
		for t := 0; t < tests && positive; t++ {
			positive = happens(rng, chance)
		}
		counts[kind(affected, positive)]++
	}
	return counts
}

func kind(affected, positive bool) int {
	switch {
	case affected && positive:
		return truePositive
	case positive:
		return falsePositive
	case affected:
		return missed
	}
	return correctNegative
}

// happens is true with the given chance, with no rounding.
func happens(rng *rand.Rand, chance *big.Rat) bool {
	return rng.Int64N(chance.Denom().Int64()) < chance.Num().Int64()
}

// hundred writes a share as a number of 100, as short as it can be.
func hundred(x *big.Rat) string {
	f, _ := new(big.Rat).Mul(x, big.NewRat(100, 1)).Float64()
	return strconv.FormatFloat(f, 'g', -1, 64)
}

// hundredths writes a share as a number of 100 with one decimal.
func hundredths(x *big.Rat) string {
	return new(big.Rat).Mul(x, big.NewRat(100, 1)).FloatString(1)
}

// whole writes an expected count, with one decimal when it is not whole.
func whole(x *big.Rat) string {
	if x.IsInt() {
		return thousands(x.Num().Int64())
	}
	before, after, _ := strings.Cut(x.FloatString(1), ".")
	n, _ := strconv.ParseInt(before, 10, 64)
	return thousands(n) + "." + after
}

func thousands(n int64) string {
	s := strconv.FormatInt(n, 10)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
}

// num writes a fraction with at most eight significant digits.
func num(r *big.Rat) string {
	x, _ := r.Float64()
	return strconv.FormatFloat(x, 'g', 8, 64)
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
