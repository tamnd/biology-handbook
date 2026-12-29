// Command carbon follows one labelled carbon of an acetyl group through the
// turns of the citric acid cycle. It is the simulation of M2, Chapter 6.
//
//	go run ./M2/carbon -out M2/carbon/out
//
// An acetyl group has two carbons, the carbonyl carbon and the methyl carbon. It
// joins oxaloacetate, which has four. In one turn two carbons leave as carbon
// dioxide, and four are left as the next oxaloacetate. The four places are:
//
//	place 1  the carboxyl group beside the keto group
//	place 2  the carbon of the keto group
//	place 3  the CH2 group
//	place 4  the other carboxyl group
//
// The two carbons that leave are always those of the places 1 and 4 of the old
// oxaloacetate, and never the two new ones. Later in the turn
// the four carbons are succinate, which is symmetric. So the enzyme can take it
// either way round, and the program throws a coin.
//
// The label comes in with one acetyl group, and all later acetyl groups have
// none. The program calculates the share of the label that is left after each
// turn, first exactly with fractions, and then with single molecules and chance.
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
	"text/tabwriter"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "carbon:", err)
		os.Exit(1)
	}
}

// place is where a carbon is at the start of a turn. The numbers 1 to 4 are
// the places in oxaloacetate.
type place int

const (
	gone     place = 0 // it leaves as carbon dioxide in this turn
	carbonyl place = 5 // in the acetyl group that comes in
	methyl   place = 6
)

// after says where a carbon is at the end of the turn, in the next
// oxaloacetate. The first answer is for a succinate that is read straight, and
// the second for one that is read the other way round.
//
// In succinate the order of the carbons is: old place 3, old place 2, methyl,
// carbonyl. The new places 1 to 4 are this list, or the same list backwards.
var after = map[place][2]place{
	1:        {gone, gone},
	2:        {2, 3},
	3:        {1, 4},
	4:        {gone, gone},
	methyl:   {3, 2},
	carbonyl: {4, 1},
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("carbon", flag.ContinueOnError)
	fs.SetOutput(w)
	turns := fs.Int("turns", 8, "the number of turns")
	turnedFlag := fs.String("turned", "1/2", "the chance that succinate is read the other way round, as 1/2 or 0.5")
	leaveFlag := fs.String("leave", "0", "the share of oxaloacetate that leaves for other paths at the end of each turn, as 1/10 or 0.1")
	molecules := fs.Int("molecules", 10000, "the number of single molecules for each of the two labels")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the files; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	turned, err := share(*turnedFlag)
	if err != nil {
		return fmt.Errorf("-turned: %w", err)
	}
	leave, err := share(*leaveFlag)
	if err != nil {
		return fmt.Errorf("-leave: %w", err)
	}
	if *turns < 1 || *turns > 60 {
		return errors.New("-turns must be from 1 to 60")
	}
	if *molecules < 1 || *molecules > 10_000_000 {
		return errors.New("-molecules must be from 1 to 10000000")
	}

	exactCarbonyl := exact(carbonyl, *turns, turned, leave)
	exactMethyl := exact(methyl, *turns, turned, leave)
	rng := rand.New(rand.NewPCG(*seed, 1))
	chance, _ := turned.Float64()
	loss, _ := leave.Float64()
	singleCarbonyl := left(rng, carbonyl, *turns, *molecules, chance, loss)
	singleMethyl := left(rng, methyl, *turns, *molecules, chance, loss)

	fmt.Fprintf(w, "The share of the label that is still in the cycle after each turn. Chance that succinate is read the other way round: %s. Share of oxaloacetate that leaves for other paths in each turn: %s.\n", turned.RatString(), leave.RatString())
	fmt.Fprintf(w, "The columns \"molecules\" count %d single molecules for each label, with the seed %d.\n\n", *molecules, *seed)
	t := tabwriter.NewWriter(w, 0, 0, 3, ' ', 0)
	fmt.Fprintln(t, "turn\tcarbonyl, exact\tmolecules\tmethyl, exact\tmolecules")
	rows := [][]string{{"turn", "carbonyl_exact", "carbonyl_share", "carbonyl_molecules", "methyl_exact", "methyl_share", "methyl_molecules", "methyl_in_the_middle", "methyl_at_the_ends", "methyl_as_co2_so_far", "methyl_by_other_paths_so_far"}}
	for n := range *turns + 1 {
		c, m := exactCarbonyl[n], exactMethyl[n]
		fmt.Fprintf(t, "%d\t%s\t%s\t%s\t%s\n", n, fraction(c.inside()), percent(singleCarbonyl[n], *molecules), fraction(m.inside()), percent(singleMethyl[n], *molecules))
		rows = append(rows, []string{strconv.Itoa(n),
			c.inside().RatString(), decimal(c.inside()), strconv.Itoa(singleCarbonyl[n]),
			m.inside().RatString(), decimal(m.inside()), strconv.Itoa(singleMethyl[n]),
			decimal(add(m.at[2], m.at[3])), decimal(add(m.at[1], m.at[4])), decimal(m.co2), decimal(m.away)})
	}
	t.Flush()
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated: go run ./M2/carbon -turns %d -turned %s -leave %s -molecules %d -seed %d -out M2/carbon/out\n", *turns, turned.RatString(), leave.RatString(), *molecules, *seed)
	if err := writeCSV(filepath.Join(*out, "shares.csv"), comment, rows); err != nil {
		return err
	}
	var c, m []string
	for n := range *turns + 1 {
		c = append(c, exactCarbonyl[n].inside().RatString())
		m = append(m, exactMethyl[n].inside().RatString())
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "turns": *turns, "turned": turned.RatString(), "leave": leave.RatString(), "molecules": *molecules, "seed": *seed,
		"carbonyl_left_exact": c, "carbonyl_left_molecules": singleCarbonyl,
		"methyl_left_exact": m, "methyl_left_molecules": singleMethyl,
	})
}

// label says where the shares of one label are at the end of a turn.
type label struct {
	at   map[place]*big.Rat // in the cycle, by place
	co2  *big.Rat           // gone as carbon dioxide in all turns so far
	away *big.Rat           // gone with oxaloacetate to other paths
}

// inside is the share that is still in the cycle.
func (l label) inside() *big.Rat {
	sum := new(big.Rat)
	for _, x := range l.at {
		sum.Add(sum, x)
	}
	return sum
}

// exact follows the shares of a label that comes in with one acetyl group. The
// first entry is the label before the first turn.
func exact(start place, turns int, turned, leave *big.Rat) []label {
	now := label{at: map[place]*big.Rat{start: one()}, co2: new(big.Rat), away: new(big.Rat)}
	list := []label{fill(now)}
	straight := new(big.Rat).Sub(one(), turned)
	stay := new(big.Rat).Sub(one(), leave)
	for range turns {
		next := fill(label{at: map[place]*big.Rat{}, co2: now.co2, away: now.away})
		for from, x := range now.at {
			for way, chance := range []*big.Rat{straight, turned} {
				part := mul(x, chance)
				to := after[from][way]
				if to == gone {
					next.co2 = add(next.co2, part)
					continue
				}
				next.away = add(next.away, mul(part, leave))
				next.at[to] = add(next.at[to], mul(part, stay))
			}
		}
		list = append(list, next)
		now = next
	}
	return list
}

// fill gives each empty place the share zero.
func fill(l label) label {
	for p := place(1); p <= 4; p++ {
		if l.at[p] == nil {
			l.at[p] = new(big.Rat)
		}
	}
	return l
}

// follow takes one molecule with one labelled carbon through the cycle. It
// returns the turn in which the label leaves, or turns + 1 when it is still
// there at the end.
func follow(rng *rand.Rand, start place, turns int, turned, leave float64) int {
	at := start
	for turn := 1; turn <= turns; turn++ {
		way := 0
		if rng.Float64() < turned {
			way = 1
		}
		at = after[at][way]
		if at == gone || rng.Float64() < leave {
			return turn
		}
	}
	return turns + 1
}

// left counts the molecules that still have their label after 0, 1, 2 and more
// turns.
func left(rng *rand.Rand, start place, turns, molecules int, turned, leave float64) []int {
	count := make([]int, turns+1)
	for range molecules {
		out := follow(rng, start, turns, turned, leave)
		for n := range out {
			count[n]++
		}
	}
	return count
}

func one() *big.Rat              { return big.NewRat(1, 1) }
func add(a, b *big.Rat) *big.Rat { return new(big.Rat).Add(a, b) }
func mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }

// share reads a number from 0 to 1.
func share(text string) (*big.Rat, error) {
	x, ok := new(big.Rat).SetString(text)
	if !ok || x.Sign() < 0 || x.Cmp(one()) > 0 {
		return nil, fmt.Errorf("%q is not a share from 0 to 1", text)
	}
	return x, nil
}

// fraction writes a share as a short fraction and as a percentage.
func fraction(x *big.Rat) string {
	p := decimalPercent(x)
	if s := x.RatString(); len(s) <= 7 && !x.IsInt() {
		return s + " = " + p
	}
	return p
}

func decimalPercent(x *big.Rat) string { return mul(x, big.NewRat(100, 1)).FloatString(2) + "%" }

func percent(count, all int) string { return decimalPercent(big.NewRat(int64(count), int64(all))) }

func decimal(x *big.Rat) string {
	s := x.FloatString(8)
	return strings.TrimSuffix(strings.TrimRight(s, "0"), ".")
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
