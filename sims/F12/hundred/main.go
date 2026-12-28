// Command hundred shows what a medicine does for one hundred people. It is the
// simulation of F12, Chapter 14.
//
//	go run ./F12/hundred -out F12/hundred/out
//
// Of 100 people with no medicine, 4 fall ill. Of the same 100 people with the
// medicine, 3 fall ill, and 2 have a side effect. The numbers are made up. The
// program draws the hundred people and says the same thing in two ways: "one
// quarter less" and "1 person in 100".
//
// Then it plays a trial many times. In a trial nobody sees the same people
// twice: one group gets the medicine and another group does not, and chance
// decides who is in which group. How often does the medicine come out better?
//
// The program writes people.csv, trials.csv, result.txt and summary.json. With
// no -out it prints the result as text.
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
		fmt.Fprintln(os.Stderr, "hundred:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("hundred", flag.ContinueOnError)
	fs.SetOutput(w)
	without := fs.Int("without", 4, "of 100 people without the medicine, how many fall ill")
	with := fs.Int("with", 3, "of 100 people with the medicine, how many fall ill")
	side := fs.Int("side", 2, "of 100 people with the medicine, how many have a side effect")
	trials := fs.Int("trials", 2000, "the number of times that each trial is played")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *without < 1 || *without > 100:
		return errors.New("-without must be from 1 to 100")
	case *with < 0 || *with > *without:
		return errors.New("-with must be from 0 to the number without the medicine")
	case *side < 0 || *side > 100:
		return errors.New("-side must be from 0 to 100")
	case *trials < 2 || *trials > 100000:
		return errors.New("-trials must be from 2 to 100000")
	}

	people := hundred(rand.New(rand.NewPCG(*seed, 1)), *without, *with, *side)
	share, fewer := fall(*without, *with)

	rng := rand.New(rand.NewPCG(*seed, 2))
	rows := [][]string{{"people_in_each_group", "medicine_better_percent", "same_percent", "medicine_worse_percent", "exact_better_percent"}}
	var played strings.Builder
	for _, size := range []int{100, 1000, 10000} {
		better, same := 0, 0
		for range *trials {
			a, b := ill(rng, size, *without), ill(rng, size, *with)
			if b < a {
				better++
			} else if a == b {
				same++
			}
		}
		of := func(n int) float64 { return 100 * float64(n) / float64(*trials) }
		exact, _ := compare(size, *without, *with)
		rows = append(rows, []string{strconv.Itoa(size), num(of(better)), num(of(same)), num(of(*trials - better - same)), num(100 * exact)})
		fmt.Fprintf(&played, "%6d people in each group: of 100 trials, the medicine does better in %3.0f, the same in %2.0f, worse in %2.0f\n", size, of(better), of(same), of(*trials-better-same))
	}

	var text strings.Builder
	fmt.Fprintf(&text, "One hundred people. The numbers are made up.\n\nWithout the medicine %d of 100 fall ill. With it %d of 100 fall ill.\n\n", *without, *with)
	text.WriteString(drawing(people))
	fmt.Fprintf(&text, "\n  .  stays well with the medicine and without it, with no side effect: %d\n  o  falls ill with the medicine and without it, with no side effect: %d\n  +  stays well because of the medicine, with no side effect: %d\n  x  has a side effect, and is not helped: %d\n  *  stays well because of the medicine, and has a side effect: %d\n",
		people.count("."), people.count("o"), people.count("+"), people.count("x"), people.count("*"))
	fmt.Fprintf(&text, "\nTwo ways to say the same thing:\n  The number of ill people falls by %s, which is %s percent: %d instead of %d.\n  The medicine keeps %s from this illness.\n", share.RatString(), num(100*float64(*without-*with)/float64(*without)), *with, *without, inHundred(*without-*with))
	if *without > *with {
		need := new(big.Rat).Quo(big.NewRat(100, 1), fewer)
		f, _ := need.Float64()
		fmt.Fprintf(&text, "So about %.0f people take the medicine for each one who stays well because of it.\n", f)
	}
	fmt.Fprintf(&text, "\nA trial has two groups of different people, so chance plays a part:\n%s", played.String())
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F12/hundred -without %d -with %d -side %d -trials %d -seed %d -out F12/hundred/out\n", *without, *with, *side, *trials, *seed)
	table := [][]string{{"person", "ill_without_medicine", "ill_with_medicine", "side_effect"}}
	for i, p := range people {
		table = append(table, []string{strconv.Itoa(i + 1), yes(p.illWithout), yes(p.illWith), yes(p.side)})
	}
	if err := writeCSV(filepath.Join(*out, "people.csv"), command, table); err != nil {
		return err
	}
	if err := writeCSV(filepath.Join(*out, "trials.csv"), command, rows); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "ill_without": *without, "ill_with": *with, "side_effects": *side, "trials": *trials, "seed": *seed,
		"fall_as_a_share_of_the_ill": share.RatString(), "fall_in_people_of_100": fewer.RatString(),
	})
}

// person is one of the hundred. In the drawing we may look at the same person
// twice, once without the medicine and once with it. In real life nobody can.
type person struct{ illWithout, illWith, side bool }

type crowd []person

// hundred mixes the places of 100 people. The first ones after the mixing fall
// ill without the medicine, and the first of these fall ill with it too. A
// second mixing chooses those with a side effect.
func hundred(rng *rand.Rand, without, with, side int) crowd {
	people := make(crowd, 100)
	for i, place := range rng.Perm(100) {
		people[place].illWithout = i < without
		people[place].illWith = i < with
	}
	for _, place := range rng.Perm(100)[:side] {
		people[place].side = true
	}
	return people
}

func (p person) mark() string {
	helped := p.illWithout && !p.illWith
	switch {
	case helped && p.side:
		return "*"
	case helped:
		return "+"
	case p.side:
		return "x"
	case p.illWith:
		return "o"
	}
	return "."
}

func (c crowd) count(mark string) int {
	n := 0
	for _, p := range c {
		if p.mark() == mark {
			n++
		}
	}
	return n
}

// drawing puts the people in ten rows of ten.
func drawing(people crowd) string {
	var b strings.Builder
	for i, p := range people {
		if i%10 == 0 {
			b.WriteString("   ")
		}
		b.WriteString(" " + p.mark())
		if i%10 == 9 {
			b.WriteString("\n")
		}
	}
	return b.String()
}

// fall says how much the risk falls: as a share of the people who fall ill
// without the medicine, and as the people in 100.
func fall(without, with int) (share, fewer *big.Rat) {
	return big.NewRat(int64(without-with), int64(without)), big.NewRat(int64(without-with), 1)
}

// ill plays one group of a trial: each person falls ill with the given chance
// in 100.
func ill(rng *rand.Rand, size, risk int) int {
	n := 0
	for range size {
		if rng.IntN(100) < risk {
			n++
		}
	}
	return n
}

// compare gives the exact chance that the group with the medicine has fewer
// ill people than the other group, and the chance that they have the same
// number.
func compare(size, without, with int) (better, same float64) {
	a, b := counts(size, without), counts(size, with)
	upTo := 0.0 // the chance of fewer than n ill people with the medicine
	for n := range a {
		better += a[n] * upTo
		same += a[n] * b[n]
		upTo += b[n]
	}
	return better, same
}

// counts is the chance of 0, 1, 2 and up to size ill people in one group (the
// binomial distribution).
func counts(size, risk int) []float64 {
	p := make([]float64, size+1)
	switch risk {
	case 0:
		p[0] = 1
		return p
	case 100:
		p[size] = 1
		return p
	}
	all, _ := math.Lgamma(float64(size + 1))
	q := float64(risk) / 100
	for n := range p {
		a, _ := math.Lgamma(float64(n + 1))
		b, _ := math.Lgamma(float64(size - n + 1))
		p[n] = math.Exp(all - a - b + float64(n)*math.Log(q) + float64(size-n)*math.Log(1-q))
	}
	return p
}

func inHundred(n int) string {
	if n == 1 {
		return "1 person in 100"
	}
	return fmt.Sprintf("%d people in 100", n)
}

func yes(b bool) string {
	if b {
		return "yes"
	}
	return "no"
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
