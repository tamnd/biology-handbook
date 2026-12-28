// Command keytree builds identification keys as trees of yes or no questions
// and counts the questions that each animal needs. It is the simulation of A1,
// Chapter 2.
//
//	go run ./A1/keytree -out A1/keytree/out
//
// The input is a table of animals and of traits with the answer yes or no. The
// table animals.csv has the ten animals of a card game and eight traits. The
// animals are real. The answers are for adult animals, and they were written by
// hand for this program.
//
// A key starts with all animals in one group. A question splits the group into
// two groups, yes and no, and each of them gets a question of its own, until
// each animal has its own end. The path of an animal is the number of questions
// from the start to its end. A question that does not split a group is not
// asked, because it teaches nothing.
//
// The program builds keys in three ways:
//
//   - by the halving rule: ask the question that splits the group most evenly,
//     and with equal splits the one that comes first in the table;
//   - by a fixed order of the traits: ask the first trait of the order that
//     splits the group. The program tries all orders;
//   - by chance: ask one of the questions that split the group, each with the
//     same chance.
//
// It writes keys.csv, orders.csv, chance.csv, every-key.csv, sizes.csv and
// summary.json. With no -out it prints a summary of one line.
package main

import (
	"bytes"
	_ "embed"
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/bits"
	"math/rand/v2"
	"os"
	"path/filepath"
	"sort"
	"strconv"
	"strings"
)

//go:embed animals.csv
var animalsCSV []byte

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "keytree:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("keytree", flag.ContinueOnError)
	fs.SetOutput(w)
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	runs := fs.Int("runs", 20000, "the number of keys that are built by chance")
	path := fs.String("table", "", "a CSV file with the columns animal, scientific_name and one column for each trait; with none, the ten animals of the card game")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a summary of one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *runs < 2 {
		return errors.New("-runs must be at least 2")
	}
	data, input := animalsCSV, "animals.csv"
	if *path != "" {
		var err error
		if data, err = os.ReadFile(*path); err != nil {
			return err
		}
		input = filepath.Base(*path)
	}
	t, err := parse(bytes.NewReader(data))
	if err != nil {
		return err
	}
	if len(t.traits) > 9 {
		return errors.New("the program tries all orders of the traits, so it takes at most 9 traits")
	}
	n := len(t.names)

	rule := t.build(t.all(), t.halve)
	longest := map[int]int{}
	var worst *node
	orders(len(t.traits), func(order []int) {
		k := t.build(t.all(), t.inOrder(order))
		l, _ := k.paths()
		longest[l]++
		if worst == nil {
			worst = k
		} else if w, _ := worst.paths(); l > w {
			worst = k
		}
	})
	rng := rand.New(rand.NewPCG(*seed, 1))
	var first *node
	chance := map[int]int{}
	var sum float64
	for range *runs {
		k := t.build(t.all(), t.byChance(rng))
		if first == nil {
			first = k
		}
		l, total := k.paths()
		chance[l]++
		sum += float64(total) / float64(n) / float64(*runs)
	}
	ruleLongest, ruleTotal := rule.paths()
	worstLongest, worstTotal := worst.paths()
	if *out == "" {
		fmt.Fprintf(w, "%d animals, %d traits: no key has a longest path below %d; halving rule: longest %d, mean %s; worst order: longest %d, mean %s; by chance: mean %s\n",
			n, len(t.traits), bound(n), ruleLongest, num(mean(ruleTotal, n)), worstLongest, num(mean(worstTotal, n)), num(sum))
		return nil
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./A1/keytree -seed %d -runs %d -out A1/keytree/out, table %s\n", *seed, *runs, input)

	keys := [][]string{{"key", "node", "parent", "answer", "depth", "animals_left", "trait", "animal"}}
	for _, k := range []struct {
		name string
		root *node
	}{{"halving", rule}, {"worst order", worst}, {"chance", first}} {
		keys = append(keys, t.rows(k.name, k.root)...)
	}
	every := [][]string{{"species", "keys", "bound", "shortest_longest_path", "keys_with_it", "greatest_longest_path", "keys_with_greatest", "mean_longest_path"}}
	for m := 2; m <= 8; m++ {
		low, high, total, count := math.MaxInt, 0, 0, map[int]int{}
		all := everyKey(m)
		for _, k := range all {
			l, _ := k.paths()
			low, high, total = min(low, l), max(high, l), total+l
			count[l]++
		}
		every = append(every, ints(m, len(all), bound(m), low, count[low], high, count[high], mean(total, len(all))))
	}
	sizes := [][]string{{"species", "bound", "halving_longest", "halving_mean", "one_at_a_time_longest", "one_at_a_time_mean", "chance_mean"}}
	for m := 1; m <= 64; m++ {
		row := line(m)
		hl, ht := row.build(row.all(), row.halve).paths()
		ol, ot := row.build(row.all(), row.inOrder(upTo(m-1))).paths()
		sizes = append(sizes, ints(m, bound(m), hl, mean(ht, m), ol, mean(ot, m), chanceMean(m)))
	}
	for name, rows := range map[string][][]string{
		"keys.csv":      keys,
		"orders.csv":    append([][]string{{"longest_path", "orders", "share"}}, counted(longest)...),
		"chance.csv":    append([][]string{{"longest_path", "keys", "share"}}, counted(chance)...),
		"every-key.csv": every,
		"sizes.csv":     sizes,
	} {
		if err := writeCSV(filepath.Join(*out, name), command, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "seed": *seed, "runs": *runs, "table": input, "animals": n, "traits": len(t.traits),
		"bound":           bound(n),
		"halving_longest": ruleLongest, "halving_mean": mean(ruleTotal, n),
		"orders": factorial(len(t.traits)), "orders_at_bound": longest[bound(n)],
		"worst_order_longest": worstLongest, "worst_order_mean": mean(worstTotal, n),
		"chance_mean": sum, "chance_share_at_bound": float64(chance[bound(n)]) / float64(*runs),
	})
}

// table holds the answers. The animals are the bits of a set, so a group of
// animals is one number and yes[q] is the group with the answer yes.
type table struct {
	names, traits []string
	yes           []uint64
}

func (t *table) all() uint64 { return math.MaxUint64 >> (64 - len(t.names)) }

func parse(r io.Reader) (*table, error) {
	c := csv.NewReader(r)
	c.Comment = '#'
	rows, err := c.ReadAll()
	if err != nil {
		return nil, err
	}
	if len(rows) < 2 || len(rows) > 65 || len(rows[0]) < 3 || rows[0][0] != "animal" || rows[0][1] != "scientific_name" {
		return nil, errors.New("the table must have the columns animal, scientific_name and the traits, and from 1 to 64 animals")
	}
	t := &table{traits: rows[0][2:], yes: make([]uint64, len(rows[0])-2)}
	seen := map[string]string{}
	for i, row := range rows[1:] {
		for q, answer := range row[2:] {
			switch answer {
			case "yes":
				t.yes[q] |= 1 << i
			case "no":
			default:
				return nil, fmt.Errorf("%s, %s: the answer is %q and not yes or no", row[0], t.traits[q], answer)
			}
		}
		answers := strings.Join(row[2:], " ")
		if other, ok := seen[answers]; ok {
			return nil, fmt.Errorf("%s and %s have the same answers, so no key of this table can tell them apart", other, row[0])
		}
		seen[answers] = row[0]
		t.names = append(t.names, row[0])
	}
	return t, nil
}

// line is a table with n animals in a row, and the questions "is its place in
// the row after the first?", "after the second?" and so on. Each group of
// neighbours can be cut at each place.
func line(n int) *table {
	t := &table{}
	for i := range n {
		t.names = append(t.names, fmt.Sprintf("animal %d", i+1))
	}
	for q := 1; q < n; q++ {
		t.traits = append(t.traits, fmt.Sprintf("after place %d", q))
		t.yes = append(t.yes, t.all()&^(1<<q-1))
	}
	return t
}

// node is a question with two branches, or an end with one animal: then the
// branches are nil.
type node struct {
	group   uint64
	trait   int
	yes, no *node
}

// build makes the key of a group. The function pick chooses from the questions
// that split the group.
func (t *table) build(group uint64, pick func(group uint64, open []int) int) *node {
	if bits.OnesCount64(group) == 1 {
		return &node{group: group}
	}
	var open []int
	for q, yes := range t.yes {
		if group&yes != 0 && group&^yes != 0 {
			open = append(open, q)
		}
	}
	q := pick(group, open)
	return &node{group, q, t.build(group&t.yes[q], pick), t.build(group&^t.yes[q], pick)}
}

// halve is the halving rule: the most even split, and the first in the table
// when two are equal.
func (t *table) halve(group uint64, open []int) int {
	best, larger := 0, math.MaxInt
	for _, q := range open {
		yes := bits.OnesCount64(group & t.yes[q])
		if part := max(yes, bits.OnesCount64(group)-yes); part < larger {
			best, larger = q, part
		}
	}
	return best
}

func (t *table) inOrder(order []int) func(uint64, []int) int {
	return func(_ uint64, open []int) int {
		for _, q := range order {
			for _, o := range open {
				if q == o {
					return q
				}
			}
		}
		return open[0]
	}
}

func (t *table) byChance(rng *rand.Rand) func(uint64, []int) int {
	return func(_ uint64, open []int) int { return open[rng.IntN(len(open))] }
}

// paths gives the longest path of a key, and the sum of the paths of all its
// animals.
func (k *node) paths() (longest, total int) {
	if k.yes == nil {
		return 0, 0
	}
	l1, t1 := k.yes.paths()
	l2, t2 := k.no.paths()
	return 1 + max(l1, l2), t1 + t2 + bits.OnesCount64(k.group)
}

func mean(total, n int) float64 { return float64(total) / float64(n) }

// bound is the logarithm of n in base 2, rounded up, in whole numbers: the
// smallest k with 2^k at least n.
func bound(n int) int { return bits.Len(uint(n - 1)) }

// chanceMean is the exact mean path of a key by chance for the animals of a
// line: 2(1 + 1/2 + ... + 1/n) - 2.
func chanceMean(n int) float64 {
	sum := 0.0
	for i := 1; i <= n; i++ {
		sum += 1 / float64(i)
	}
	return 2*sum - 2
}

// everyKey gives every key for n animals when each split of each group has a
// question. Two keys that differ only by an exchange of yes and no count once,
// so the animal with the lowest number is always on the side "yes".
func everyKey(n int) []*node {
	done := map[uint64][]*node{}
	var keys func(group uint64) []*node
	keys = func(group uint64) []*node {
		if ks, ok := done[group]; ok {
			return ks
		}
		var ks []*node
		if bits.OnesCount64(group) == 1 {
			ks = []*node{{group: group}}
		}
		lowest := group & -group
		for no := (group - 1) & group; no != 0; no = (no - 1) & group {
			if no&lowest != 0 {
				continue
			}
			for _, a := range keys(group &^ no) {
				for _, b := range keys(no) {
					ks = append(ks, &node{group: group, yes: a, no: b})
				}
			}
		}
		done[group] = ks
		return ks
	}
	return keys(1<<n - 1)
}

// orders calls f with each order of the numbers 0 to n-1.
func orders(n int, f func([]int)) {
	order := upTo(n)
	var next func(int)
	next = func(i int) {
		if i == n {
			f(order)
			return
		}
		for j := i; j < n; j++ {
			order[i], order[j] = order[j], order[i]
			next(i + 1)
			order[i], order[j] = order[j], order[i]
		}
	}
	next(0)
}

func upTo(n int) []int {
	xs := make([]int, n)
	for i := range xs {
		xs[i] = i
	}
	return xs
}

func factorial(n int) int {
	f := 1
	for i := 2; i <= n; i++ {
		f *= i
	}
	return f
}

// rows writes a key as a table with one row for each question and each end.
func (t *table) rows(name string, root *node) [][]string {
	var rows [][]string
	var add func(k *node, parent, depth int, answer string)
	add = func(k *node, parent, depth int, answer string) {
		id := len(rows) + 1
		trait, animal, from := "", "", ""
		if k.yes == nil {
			animal = t.names[bits.TrailingZeros64(k.group)]
		} else {
			trait = t.traits[k.trait]
		}
		if parent > 0 {
			from = strconv.Itoa(parent)
		}
		rows = append(rows, []string{name, strconv.Itoa(id), from, answer, strconv.Itoa(depth), strconv.Itoa(bits.OnesCount64(k.group)), trait, animal})
		if k.yes != nil {
			add(k.yes, id, depth+1, "yes")
			add(k.no, id, depth+1, "no")
		}
	}
	add(root, 0, 0, "")
	return rows
}

func counted(counts map[int]int) [][]string {
	var ls []int
	sum := 0
	for l, c := range counts {
		ls = append(ls, l)
		sum += c
	}
	sort.Ints(ls)
	var rows [][]string
	for _, l := range ls {
		rows = append(rows, ints(l, counts[l], mean(counts[l], sum)))
	}
	return rows
}

// ints writes a row of whole numbers and of numbers with a fraction.
func ints(values ...any) []string {
	var row []string
	for _, v := range values {
		switch x := v.(type) {
		case int:
			row = append(row, strconv.Itoa(x))
		case float64:
			row = append(row, num(x))
		}
	}
	return row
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
