// Command luck tests ten thousand lucky charms that do nothing. It is the
// simulation of F12, Chapter 16.
//
//	go run ./F12/luck -out F12/luck/out
//
// Each charm is tested with 30 tosses of a coin. A person holds the charm and
// calls the side. With no help at all, about half of the calls are right. A
// charm "looks useful" when it has so many right calls that luck gives this
// result, or a better one, at most 5 times in 100. For 30 tosses this means 20
// right calls or more.
//
// The charms that look useful are then tested again, and once more.
//
// The program writes calls.csv, rounds.csv, result.txt and summary.json. With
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
		fmt.Fprintln(os.Stderr, "luck:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("luck", flag.ContinueOnError)
	fs.SetOutput(w)
	charms := fs.Int("charms", 10000, "the number of charms")
	tosses := fs.Int("tosses", 30, "the number of tosses for each charm")
	percent := fs.Int("limit", 5, "a charm looks useful when luck does as well at most this many times in 100")
	right := fs.Int("right", 50, "how many calls of 100 are right with a charm: 50 when it does nothing")
	rounds := fs.Int("rounds", 3, "the number of rounds; only charms that look useful go to the next one")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *charms < 1 || *charms > 100000:
		return errors.New("-charms must be from 1 to 100000")
	case *tosses < 10 || *tosses > 1000:
		return errors.New("-tosses must be from 10 to 1000")
	case *percent < 1 || *percent > 50:
		return errors.New("-limit must be from 1 to 50")
	case *right < 0 || *right > 100:
		return errors.New("-right must be from 0 to 100")
	case *rounds < 1 || *rounds > 10:
		return errors.New("-rounds must be from 1 to 10")
	}

	need := needed(*tosses, *percent)
	chance := atLeast(*tosses, need, *right) // for one charm in one round
	byLuck := atLeast(*tosses, need, 50)

	rng := rand.New(rand.NewPCG(*seed, 1))
	table := [][]string{{"round", "charms_tested", "look_useful", "expected"}}
	seen := make([]int, *tosses+1)
	var text strings.Builder
	what := "None of them does anything."
	if *right != 50 {
		what = fmt.Sprintf("With a charm, %d calls of 100 are right.", *right)
	}
	fmt.Fprintf(&text, "%d charms. %s\nEach one is tested with %d tosses of a coin.\nA charm looks useful with %d right calls or more. Luck does that %.1f times in 100.\n\n",
		*charms, what, *tosses, need, 100*byLuck)
	left, expected, first := *charms, float64(*charms), 0
	for r := 1; r <= *rounds; r++ {
		useful := 0
		for range left {
			calls := test(rng, *tosses, *right)
			if r == 1 {
				seen[calls]++
			}
			if calls >= need {
				useful++
			}
		}
		expected *= chance
		table = append(table, []string{strconv.Itoa(r), strconv.Itoa(left), strconv.Itoa(useful), num(expected)})
		fmt.Fprintf(&text, "Test %d: %5d charms tested, %4d look useful\n", r, left, useful)
		if r == 1 {
			first = useful
		}
		left = useful
	}
	if *right == 50 {
		text.WriteString("\nEach charm that looks useful here is an accident. A test that is done again finds most of the accidents.\n")
	}
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F12/luck -charms %d -tosses %d -limit %d -right %d -rounds %d -seed %d -out F12/luck/out\n", *charms, *tosses, *percent, *right, *rounds, *seed)
	calls := [][]string{{"right_calls", "charms", "expected", "looks_useful"}}
	for n, count := range seen {
		e := float64(*charms) * exactly(*tosses, n, *right)
		if count == 0 && e < 0.5 {
			continue
		}
		looks := "no"
		if n >= need {
			looks = "yes"
		}
		calls = append(calls, []string{strconv.Itoa(n), strconv.Itoa(count), num(e), looks})
	}
	if err := writeCSV(filepath.Join(*out, "calls.csv"), command, calls); err != nil {
		return err
	}
	if err := writeCSV(filepath.Join(*out, "rounds.csv"), command, table); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "charms": *charms, "tosses": *tosses, "limit_percent": *percent, "right_percent": *right, "seed": *seed,
		"right_calls_needed": need, "chance_by_luck": round(byLuck),
		"look_useful_first_test": first, "share_first_test": round(float64(first) / float64(*charms)), "expected_first_test": round(float64(*charms) * chance),
	})
}

// test tosses the coin and counts the right calls.
func test(rng *rand.Rand, tosses, right int) int {
	calls := 0
	for range tosses {
		if rng.IntN(100) < right {
			calls++
		}
	}
	return calls
}

// needed is the smallest number of right calls that luck reaches at most so
// many times in 100. The program counts the ways to get each number of right
// calls, in whole numbers, so nothing is rounded.
func needed(tosses, percent int) int {
	ways := new(big.Int)
	all := new(big.Int).Lsh(big.NewInt(int64(percent)), uint(tosses))
	for n := tosses; ; n-- {
		ways.Add(ways, new(big.Int).Binomial(int64(tosses), int64(n)))
		if new(big.Int).Mul(ways, big.NewInt(100)).Cmp(all) > 0 {
			return n + 1
		}
	}
}

// exactly is the exact chance of n right calls.
func exactly(tosses, n, right int) float64 {
	ways := new(big.Int).Binomial(int64(tosses), int64(n))
	ways.Mul(ways, new(big.Int).Exp(big.NewInt(int64(right)), big.NewInt(int64(n)), nil))
	ways.Mul(ways, new(big.Int).Exp(big.NewInt(int64(100-right)), big.NewInt(int64(tosses-n)), nil))
	p, _ := new(big.Rat).SetFrac(ways, new(big.Int).Exp(big.NewInt(100), big.NewInt(int64(tosses)), nil)).Float64()
	return p
}

func atLeast(tosses, n, right int) float64 {
	sum := 0.0
	for k := tosses; k >= n; k-- {
		sum += exactly(tosses, k, right)
	}
	return sum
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
