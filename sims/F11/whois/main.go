// Command whois counts how often two invented people agree at a set of genetic
// markers. It is the simulation of F11, Chapter 5.
//
//	go run ./F11/whois -out F11/whois/out
//
// Each marker has two forms, A and B. A person has two copies, one from each
// parent, so a person is AA, AB or BB. The share of form A among all copies is
// q. Two unrelated people agree at one marker with the chance
//
//	q^4 + (2q(1 - q))^2 + (1 - q)^4,
//
// which is 3/8 for q = 1/2. Two full siblings agree more often, because they
// have copies from the same two parents: 19/32 for q = 1/2. For k independent
// markers the chance is the product of k such numbers.
//
// The program works out these chances with fractions. Then it makes many pairs
// of invented people by chance and counts the pairs that agree. It compares
// only pairs that it has made itself. It reads no file.
//
// It writes exact.csv, draws.csv, result.txt and summary.json. With no -out it
// prints the result as text.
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
		fmt.Fprintln(os.Stderr, "whois:", err)
		os.Exit(1)
	}
}

const mostDrawn = 8 // pairs are drawn for 1 to 8 markers

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("whois", flag.ContinueOnError)
	fs.SetOutput(w)
	share := fs.String("q", "1/2", "the share of form A at each marker, such as 1/2 or 0.1")
	markers := fs.Int("markers", 30, "the number of markers in the last row of the table")
	crowd := fs.Int64("crowd", 1000000, "the number of unrelated people in the crowd")
	pairs := fs.Int("pairs", 200000, "the number of pairs that are drawn for each number of markers")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	q, err := parseShare(*share)
	switch {
	case err != nil:
		return err
	case *markers < 1 || *markers > 200:
		return errors.New("-markers must be from 1 to 200")
	case *crowd < 2 || *crowd > 10000000000:
		return errors.New("-crowd must be from 2 to 10000000000")
	case *pairs < 100 || *pairs > 5000000:
		return errors.New("-pairs must be from 100 to 5000000")
	}

	strangers, siblings := unrelated(q), fullSiblings(q)
	var text strings.Builder
	fmt.Fprintf(&text, "All people here are invented. Each marker has two forms, and form A has the share %s.\n", q.RatString())
	fmt.Fprintf(&text, "At one marker two unrelated people agree with chance %s, and two full siblings with chance %s.\n\n", strangers.RatString(), siblings.RatString())

	fmt.Fprintf(&text, "Exact, for independent markers, and for a crowd of %s unrelated people:\n\n", thousands(*crowd))
	fmt.Fprintf(&text, "%8s  %18s  %27s  %16s\n", "markers", "unrelated agree", "pairs expected in the crowd", "siblings agree")
	exact := [][]string{{"markers", "chance_unrelated", "expected_pairs_in_crowd", "chance_full_siblings"}}
	for _, k := range rows(*markers) {
		p, s := power(strangers, k), power(siblings, k)
		e := new(big.Rat).Mul(p, pairsIn(*crowd))
		fmt.Fprintf(&text, "%8d  %18s  %27s  %16s\n", k, short(p), short(e), short(s))
		exact = append(exact, []string{strconv.Itoa(k), num(p), num(e), num(s)})
	}
	last, lastSiblings := power(strangers, *markers), power(siblings, *markers)
	ratio := new(big.Rat).Quo(lastSiblings, last)
	fmt.Fprintf(&text, "\nRelatives change the answer. At %d markers two full siblings agree %s times as often as two unrelated people.\n", *markers, short(ratio))

	fmt.Fprintf(&text, "\nBy chance, with %s new pairs in each row:\n\n", thousands(int64(*pairs)))
	fmt.Fprintf(&text, "%8s  %26s  %26s\n%8s  %8s %8s %8s  %8s %8s %8s\n", "", "unrelated pairs that agree", "sibling pairs that agree",
		"markers", "drawn", "expected", "errors", "drawn", "expected", "errors")
	draws := [][]string{{"markers", "pairs", "unrelated_agree", "unrelated_expected", "unrelated_standard_errors", "siblings_agree", "siblings_expected", "siblings_standard_errors"}}
	rng := rand.New(rand.NewPCG(*seed, 1))
	most := 0.0
	for k := 1; k <= mostDrawn; k++ {
		a := count(rng, drawStrangers, q, k, *pairs)
		b := count(rng, drawSiblings, q, k, *pairs)
		ea, za := compare(a, *pairs, power(strangers, k))
		eb, zb := compare(b, *pairs, power(siblings, k))
		most = max(most, math.Abs(za), math.Abs(zb))
		fmt.Fprintf(&text, "%8d  %8d %8.0f %+8.1f  %8d %8.0f %+8.1f\n", k, a, ea, za, b, eb, zb)
		draws = append(draws, []string{strconv.Itoa(k), strconv.Itoa(*pairs), strconv.Itoa(a), sig(ea), sig(za), strconv.Itoa(b), sig(eb), sig(zb)})
	}
	verdict := "All counts are within four standard errors of the exact value."
	if most > 4 {
		verdict = "At least one count is more than four standard errors from the exact value."
	}
	fmt.Fprintf(&text, "\n\"errors\" is the distance from the expected number in standard errors. %s\n", verdict)
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F11/whois -q %s -markers %d -crowd %d -pairs %d -seed %d -out F11/whois/out\n", q.RatString(), *markers, *crowd, *pairs, *seed)
	if err := writeCSV(filepath.Join(*out, "exact.csv"), command, exact); err != nil {
		return err
	}
	if err := writeCSV(filepath.Join(*out, "draws.csv"), command, draws); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "share_of_form_a": q.RatString(), "markers": *markers, "crowd": *crowd, "pairs": *pairs, "seed": *seed,
		"one_marker_unrelated": strangers.RatString(), "one_marker_siblings": siblings.RatString(),
		"all_markers_unrelated": num(last), "all_markers_siblings": num(lastSiblings), "siblings_over_unrelated": num(ratio),
		"largest_distance_in_standard_errors": sig(most),
	})
}

// parseShare reads a share between 0 and 1. The program draws with whole
// numbers below the denominator, so the fraction must have a small one.
func parseShare(s string) (*big.Rat, error) {
	bad := errors.New("-q must be a share between 0 and 1, such as 1/2 or 0.1, with a denominator of at most 1000000")
	if len(s) > 20 || strings.ContainsAny(s, "eEpPxX") {
		return nil, bad
	}
	q, ok := new(big.Rat).SetString(s)
	if !ok || q.Sign() <= 0 || q.Cmp(one()) >= 0 || q.Denom().Cmp(big.NewInt(1000000)) > 0 {
		return nil, bad
	}
	return q, nil
}

func one() *big.Rat { return big.NewRat(1, 1) }

// unrelated is the chance that two unrelated people agree at one marker: both
// AA, both AB or both BB.
func unrelated(q *big.Rat) *big.Rat {
	r := new(big.Rat).Sub(one(), q)
	mixed := new(big.Rat).Mul(big.NewRat(2, 1), new(big.Rat).Mul(q, r))
	sum := new(big.Rat).Add(power(q, 4), power(r, 4))
	return sum.Add(sum, power(mixed, 2))
}

// fullSiblings is the chance that two full siblings agree at one marker. One
// quarter of the pairs have both copies from the same places in their parents,
// and they always agree. One half have one copy in common, and they agree when
// the two other copies have the same form. One quarter have no copy in common,
// and they agree as often as unrelated people.
func fullSiblings(q *big.Rat) *big.Rat {
	r := new(big.Rat).Sub(one(), q)
	sameForm := new(big.Rat).Add(power(q, 2), power(r, 2))
	sum := big.NewRat(1, 4)
	sum.Add(sum, new(big.Rat).Mul(big.NewRat(1, 2), sameForm))
	return sum.Add(sum, new(big.Rat).Mul(big.NewRat(1, 4), unrelated(q)))
}

func power(x *big.Rat, k int) *big.Rat {
	n := big.NewInt(int64(k))
	return new(big.Rat).SetFrac(new(big.Int).Exp(x.Num(), n, nil), new(big.Int).Exp(x.Denom(), n, nil))
}

// pairsIn is the number of pairs in a crowd, n(n - 1)/2.
func pairsIn(n int64) *big.Rat {
	return new(big.Rat).SetInt(new(big.Int).Binomial(n, 2))
}

// rows gives the numbers of markers of the table.
func rows(last int) []int {
	var ks []int
	for _, k := range []int{1, 5, 10, 20} {
		if k < last {
			ks = append(ks, k)
		}
	}
	return append(ks, last)
}

// person is the number of A copies of one person at one marker: 2, 1 or 0.
type person int

// copyOf draws one copy: 1 for form A and 0 for form B.
func copyOf(rng *rand.Rand, q *big.Rat) int {
	if rng.Int64N(q.Denom().Int64()) < q.Num().Int64() {
		return 1
	}
	return 0
}

// drawStrangers draws two unrelated people at one marker.
func drawStrangers(rng *rand.Rand, q *big.Rat) (person, person) {
	return person(copyOf(rng, q) + copyOf(rng, q)), person(copyOf(rng, q) + copyOf(rng, q))
}

// drawSiblings draws two parents at one marker. Each child then gets one of
// the two copies of each parent.
func drawSiblings(rng *rand.Rand, q *big.Rat) (person, person) {
	mother := [2]int{copyOf(rng, q), copyOf(rng, q)}
	father := [2]int{copyOf(rng, q), copyOf(rng, q)}
	child := func() person { return person(mother[rng.IntN(2)] + father[rng.IntN(2)]) }
	return child(), child()
}

// count draws pairs and counts those that agree at all k markers. Each marker
// is drawn anew, so the markers are independent.
func count(rng *rand.Rand, draw func(*rand.Rand, *big.Rat) (person, person), q *big.Rat, k, pairs int) int {
	agree := 0
	for range pairs {
		same := true
		for m := 0; m < k && same; m++ {
			a, b := draw(rng, q)
			same = a == b
		}
		if same {
			agree++
		}
	}
	return agree
}

// compare gives the expected number of pairs that agree, and how far the count
// is from it in standard errors.
func compare(count, pairs int, chance *big.Rat) (expected, off float64) {
	p, _ := chance.Float64()
	expected = float64(pairs) * p
	return expected, (float64(count) - expected) / math.Sqrt(expected*(1-p))
}

// short writes a number for people: 0.375, 187,499,812,500 or 1.7 x 10^-13.
func short(r *big.Rat) string {
	x, _ := r.Float64()
	switch {
	case x >= 100 && x < 1e15:
		return thousands(int64(math.Round(x)))
	case x >= 0.001 && x < 100:
		return strconv.FormatFloat(x, 'g', 3, 64)
	}
	number, exponent, _ := strings.Cut(strconv.FormatFloat(x, 'e', 1, 64), "e")
	e, _ := strconv.Atoi(exponent)
	return fmt.Sprintf("%s x 10^%d", number, e)
}

func thousands(n int64) string {
	s := strconv.FormatInt(n, 10)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
}

// num writes a fraction with six significant digits.
func num(r *big.Rat) string {
	x, _ := r.Float64()
	return sig(x)
}

func sig(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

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
