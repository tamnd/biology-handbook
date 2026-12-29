// Command balance checks the ten steps of glycolysis atom by atom, and finds
// the net equation and the totals that no step changes. It is the simulation of
// M2, Chapter 4.
//
//	go run ./M2/balance -out M2/balance/out
//
// The ten steps are a matrix of whole numbers. It has one row for each substance
// and one column for each step: -1 when the step uses the substance, +1 when it
// makes it, 0 when it does neither. A second table holds the atoms and the
// charge of each substance. A step balances when its column, multiplied by the
// second table, gives zero for each element and for the charge.
//
// The same matrix gives two more things:
//
//   - The net equation. No sugar phosphate may pile up between glucose and
//     pyruvate. This says how often each step runs for one glucose.
//   - The totals that stay. A row of weights that sends each column to zero is
//     a total that no step changes, such as NAD + NADH.
//
// All numbers are whole numbers or fractions, so nothing is rounded. The program
// prints its tables. With -out it also writes them as files.
package main

import (
	"encoding/csv"
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math/big"
	"os"
	"path/filepath"
	"regexp"
	"slices"
	"strconv"
	"strings"
	"text/tabwriter"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "balance:", err)
		os.Exit(1)
	}
}

// substance is one row of the matrix, with its formula and charge at pH 7.3.
type substance struct {
	name    string
	chebi   string // the entries of ChEBI that Rhea names
	formula string
	charge  int
	between bool // it lies on the road between glucose and pyruvate
}

// The formulas and charges are those of Rhea, read on 29 December 2026. Rhea
// has two entries for glucose 6-phosphate: step 1 makes the sugar with no word
// on its ring, and step 2 uses the alpha form. The atoms are the same, so the
// table has one row.
var substances = []substance{
	{"glucose", "CHEBI:4167", "C6H12O6", 0, false},
	{"ATP", "CHEBI:30616", "C10H12N5O13P3", -4, false},
	{"ADP", "CHEBI:456216", "C10H12N5O10P2", -3, false},
	{"H+", "CHEBI:15378", "H", 1, false},
	{"glucose 6-phosphate", "CHEBI:61548 CHEBI:58225", "C6H11O9P", -2, true},
	{"fructose 6-phosphate", "CHEBI:57634", "C6H11O9P", -2, true},
	{"fructose 1,6-bisphosphate", "CHEBI:32966", "C6H10O12P2", -4, true},
	{"dihydroxyacetone phosphate", "CHEBI:57642", "C3H5O6P", -2, true},
	{"glyceraldehyde 3-phosphate", "CHEBI:59776", "C3H5O6P", -2, true},
	{"phosphate", "CHEBI:43474", "HO4P", -2, false},
	{"NAD", "CHEBI:57540", "C21H26N7O14P2", -1, false},
	{"NADH", "CHEBI:57945", "C21H27N7O14P2", -2, false},
	{"1,3-bisphosphoglycerate", "CHEBI:57604", "C3H4O10P2", -4, true},
	{"3-phosphoglycerate", "CHEBI:58272", "C3H4O7P", -3, true},
	{"2-phosphoglycerate", "CHEBI:58289", "C3H4O7P", -3, true},
	{"phosphoenolpyruvate", "CHEBI:58702", "C3H2O6P", -3, true},
	{"H2O", "CHEBI:15377", "H2O", 0, false},
	{"pyruvate", "CHEBI:15361", "C3H3O3", -1, false},
}

// step is one column of the matrix, in the direction of glycolysis. Rhea gives
// one number to a reaction in both directions, and it writes the steps 5, 7, 8
// and 10 the other way round.
type step struct {
	rhea     string
	enzyme   string
	equation string
}

var glycolysis = []step{
	{"RHEA:17825", "hexokinase", "glucose + ATP -> glucose 6-phosphate + ADP + H+"},
	{"RHEA:11816", "glucose-6-phosphate isomerase", "glucose 6-phosphate -> fructose 6-phosphate"},
	{"RHEA:16109", "phosphofructokinase", "fructose 6-phosphate + ATP -> fructose 1,6-bisphosphate + ADP + H+"},
	{"RHEA:14729", "aldolase", "fructose 1,6-bisphosphate -> dihydroxyacetone phosphate + glyceraldehyde 3-phosphate"},
	{"RHEA:18585", "triose-phosphate isomerase", "dihydroxyacetone phosphate -> glyceraldehyde 3-phosphate"},
	{"RHEA:10300", "glyceraldehyde-3-phosphate dehydrogenase", "glyceraldehyde 3-phosphate + phosphate + NAD -> 1,3-bisphosphoglycerate + NADH + H+"},
	{"RHEA:14801", "phosphoglycerate kinase", "1,3-bisphosphoglycerate + ADP -> 3-phosphoglycerate + ATP"},
	{"RHEA:15901", "phosphoglycerate mutase", "3-phosphoglycerate -> 2-phosphoglycerate"},
	{"RHEA:10164", "enolase", "2-phosphoglycerate -> phosphoenolpyruvate + H2O"},
	{"RHEA:18157", "pyruvate kinase", "phosphoenolpyruvate + ADP + H+ -> pyruvate + ATP"},
}

// parts are the columns of the table of atoms. The charge comes last.
var parts = []string{"C", "H", "N", "O", "P", "S", "charge"}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("balance", flag.ContinueOnError)
	fs.SetOutput(w)
	forget := fs.Int("forget", 0, "leave the proton out of this step (1, 3, 6 or 10), to see the check find a fault; 0 leaves out none")
	all := fs.Bool("all", false, "print all totals that stay, and not only the ones with a plain meaning")
	out := fs.String("out", "", "the folder for the files; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	steps, err := forgetProton(glycolysis, *forget)
	if err != nil {
		return err
	}
	matrix, err := matrixOf(steps)
	if err != nil {
		return err
	}

	// 1. Each step.
	fmt.Fprintln(w, "1. The check of each step. A number is the count on both sides of the arrow.")
	fmt.Fprintln(w)
	checks := [][]string{append([]string{"step", "rhea", "enzyme"}, parts...)}
	var faults []string
	for j, s := range steps {
		left, right := sides(column(matrix, j))
		row := []string{strconv.Itoa(j + 1), s.rhea, s.enzyme}
		for k := range parts {
			row = append(row, both(left[k], right[k]))
			if left[k] != right[k] {
				faults = append(faults, fmt.Sprintf("step %d: %s is %d on the left and %d on the right", j+1, parts[k], left[k], right[k]))
			}
		}
		checks = append(checks, row)
	}
	printTable(w, checks)
	if len(faults) > 0 {
		fmt.Fprintf(w, "\n%s\n", strings.Join(faults, "\n"))
		return fmt.Errorf("the steps do not balance: %d faults", len(faults))
	}
	fmt.Fprintf(w, "\nAll %d steps balance.\n", len(steps))

	// 2. The net equation.
	times, err := timesEachStepRuns(matrix)
	if err != nil {
		return err
	}
	net := multiply(matrix, times)
	left, right := sides(net)
	fmt.Fprintf(w, "\n2. The net equation\n\nNothing piles up between glucose and pyruvate when the steps run %s times.\n%s\n", join(times), equation(net))
	var counts []string
	for k, p := range parts {
		counts = append(counts, p+" "+both(left[k], right[k]))
	}
	fmt.Fprintf(w, "On each side: %s.\n", strings.Join(counts, ", "))

	// 3. The totals that stay.
	kept := totals(matrix)
	independent := len(substances) - rank(matrix)
	fmt.Fprintf(w, "\n3. The totals that no step changes\n\n%d substances and %d steps leave %d independent totals. With positive weights, %d totals are as short as they can be.\n",
		len(substances), len(steps), independent, len(kept))
	for _, t := range kept {
		if m := meaning(t); m != "" {
			fmt.Fprintf(w, "  %s\n      %s\n", side(t), m)
		} else if *all {
			fmt.Fprintf(w, "  %s\n", side(t))
		}
	}
	if *out == "" {
		return nil
	}

	// The files.
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	table := [][]string{append(append([]string{"substance", "chebi", "formula"}, parts...), "weight_in_net_equation")}
	grid := [][]string{{"substance"}}
	for j := range steps {
		grid[0] = append(grid[0], fmt.Sprintf("step_%d", j+1))
	}
	for i, s := range substances {
		row := []string{s.name, s.chebi, s.formula}
		for _, n := range s.atoms() {
			row = append(row, strconv.Itoa(n))
		}
		table = append(table, append(row, strconv.Itoa(net[i])))
		grid = append(grid, append([]string{s.name}, strings.Fields(join(matrix[i]))...))
	}
	list := [][]string{{"step", "rhea", "enzyme", "equation", "times_for_one_glucose"}}
	for j, s := range steps {
		list = append(list, []string{strconv.Itoa(j + 1), s.rhea, s.enzyme, s.equation, strconv.Itoa(times[j])})
	}
	rows := [][]string{{"total", "meaning"}}
	for _, t := range kept {
		rows = append(rows, []string{side(t), meaning(t)})
	}
	for name, rows := range map[string][][]string{"substances.csv": table, "matrix.csv": grid, "steps.csv": list, "checks.csv": checks, "totals.csv": rows} {
		if err := writeCSV(filepath.Join(*out, name), "# calculated from the formulas of Rhea at pH 7.3: go run ./M2/balance -out M2/balance/out\n", rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"calculated": true, "steps": len(steps), "substances": len(substances), "faults": len(faults),
		"times_each_step_runs": times, "net_equation": equation(net),
		"independent_totals": independent, "shortest_positive_totals": len(kept),
	})
}

// forgetProton gives a copy of the steps in which one step has lost its proton.
func forgetProton(steps []step, number int) ([]step, error) {
	steps = slices.Clone(steps)
	if number == 0 {
		return steps, nil
	}
	if number < 0 || number > len(steps) || !strings.Contains(steps[number-1].equation, " + H+") {
		return nil, fmt.Errorf("-forget %d: only the steps 1, 3, 6 and 10 have a proton", number)
	}
	s := &steps[number-1]
	s.equation = strings.Replace(s.equation, " + H+", "", 1)
	return steps, nil
}

// matrixOf reads the equations. The row is the substance, the column the step.
func matrixOf(steps []step) ([][]int, error) {
	matrix := make([][]int, len(substances))
	for i := range matrix {
		matrix[i] = make([]int, len(steps))
	}
	for j, s := range steps {
		left, right, ok := strings.Cut(s.equation, " -> ")
		if !ok {
			return nil, fmt.Errorf("%s: no arrow", s.rhea)
		}
		for sign, names := range map[int]string{-1: left, 1: right} {
			for _, name := range strings.Split(names, " + ") {
				i := slices.IndexFunc(substances, func(x substance) bool { return x.name == name })
				if i < 0 {
					return nil, fmt.Errorf("%s: %q is not in the table", s.rhea, name)
				}
				matrix[i][j] += sign
			}
		}
	}
	return matrix, nil
}

var element = regexp.MustCompile(`([A-Z][a-z]?)(\d*)`)

// atoms counts the atoms of a formula in the order of parts, then the charge.
func (s substance) atoms() []int {
	n := make([]int, len(parts))
	for _, m := range element.FindAllStringSubmatch(s.formula, -1) {
		count := 1
		if m[2] != "" {
			count, _ = strconv.Atoi(m[2])
		}
		n[slices.Index(parts, m[1])] += count
	}
	n[len(parts)-1] = s.charge
	return n
}

// sides adds up the atoms and the charge of what a reaction uses and of what it
// makes.
func sides(reaction []int) (left, right []int) {
	left, right = make([]int, len(parts)), make([]int, len(parts))
	for i, x := range reaction {
		for k, n := range substances[i].atoms() {
			if x < 0 {
				left[k] -= x * n
			} else {
				right[k] += x * n
			}
		}
	}
	return left, right
}

func column(matrix [][]int, j int) []int {
	c := make([]int, len(matrix))
	for i := range matrix {
		c[i] = matrix[i][j]
	}
	return c
}

// multiply gives the change of each substance when each step runs so many times.
func multiply(matrix [][]int, times []int) []int {
	change := make([]int, len(matrix))
	for i, row := range matrix {
		for j, x := range row {
			change[i] += x * times[j]
		}
	}
	return change
}

// timesEachStepRuns finds the smallest whole numbers with which no substance
// between glucose and pyruvate is left over.
func timesEachStepRuns(matrix [][]int) ([]int, error) {
	var road [][]int
	for i, s := range substances {
		if s.between {
			road = append(road, matrix[i])
		}
	}
	rows, pivots := reduce(road)
	n := len(matrix[0])
	if len(pivots) != n-1 {
		return nil, fmt.Errorf("the steps can run in %d independent ways, not in one", n-len(pivots))
	}
	free := 0
	for slices.Contains(pivots, free) {
		free++
	}
	// Give the free step the number 1 and read the others from the rows.
	answer := make([]*big.Rat, n)
	answer[free] = big.NewRat(1, 1)
	for r, p := range pivots {
		answer[p] = new(big.Rat).Neg(rows[r][free])
	}
	// Multiply by the smallest number that makes all of them whole.
	scale := big.NewInt(1)
	for _, x := range answer {
		g := new(big.Int).GCD(nil, nil, scale, x.Denom())
		scale.Mul(scale, new(big.Int).Div(x.Denom(), g))
	}
	times := make([]int, n)
	for j, x := range answer {
		times[j] = int(new(big.Rat).Mul(x, new(big.Rat).SetInt(scale)).Num().Int64())
	}
	return times, nil
}

// reduce brings a matrix to its reduced form with exact fractions, and names
// the column of the leading 1 of each row.
func reduce(matrix [][]int) (rows [][]*big.Rat, pivots []int) {
	for _, row := range matrix {
		r := make([]*big.Rat, len(row))
		for j, x := range row {
			r[j] = big.NewRat(int64(x), 1)
		}
		rows = append(rows, r)
	}
	for j := range matrix[0] {
		top := len(pivots)
		at := top
		for at < len(rows) && rows[at][j].Sign() == 0 {
			at++
		}
		if at == len(rows) {
			continue
		}
		rows[top], rows[at] = rows[at], rows[top]
		lead := new(big.Rat).Set(rows[top][j])
		for k := range rows[top] {
			rows[top][k].Quo(rows[top][k], lead)
		}
		for i := range rows {
			if i == top || rows[i][j].Sign() == 0 {
				continue
			}
			times := new(big.Rat).Set(rows[i][j])
			for k := range rows[i] {
				rows[i][k].Sub(rows[i][k], new(big.Rat).Mul(times, rows[top][k]))
			}
		}
		pivots = append(pivots, j)
	}
	return rows, pivots
}

func rank(matrix [][]int) int {
	_, pivots := reduce(matrix)
	return len(pivots)
}

// totals finds the rows of whole positive weights that send each column of the
// matrix to zero. It keeps the shortest ones: none has all the substances of
// another one and more besides. Each other positive total is a sum of these.
//
// It starts with each substance on its own and takes the steps one after the
// other. A sum that the step raises and a sum that the step lowers are added
// with weights with which the step changes nothing.
func totals(matrix [][]int) [][]int {
	n := len(matrix)
	var sums [][]int // the weights of each sum
	for i := range n {
		one := make([]int, n)
		one[i] = 1
		sums = append(sums, one)
	}
	for j := range matrix[0] {
		c := column(matrix, j)
		var next [][]int
		for _, a := range sums {
			up := dot(a, c)
			if up == 0 {
				next = append(next, a)
			}
			if up <= 0 {
				continue
			}
			for _, b := range sums {
				down := -dot(b, c)
				if down <= 0 {
					continue
				}
				mixed, g := make([]int, n), 0
				for i := range mixed {
					mixed[i] = down*a[i] + up*b[i]
					g = gcd(g, mixed[i])
				}
				for i := range mixed {
					mixed[i] /= g
				}
				next = append(next, mixed)
			}
		}
		sums = shortest(next)
	}
	slices.SortStableFunc(sums, func(a, b []int) int { return size(a) - size(b) })
	return sums
}

// shortest drops copies, and each sum that has all the substances of another one
// and more.
func shortest(sums [][]int) [][]int {
	var kept [][]int
	for _, a := range sums {
		longer := slices.ContainsFunc(sums, func(b []int) bool { return size(b) < size(a) && within(b, a) })
		copied := slices.ContainsFunc(kept, func(b []int) bool { return slices.Equal(a, b) })
		if !longer && !copied {
			kept = append(kept, a)
		}
	}
	return kept
}

// within says whether each substance of a is also in b.
func within(a, b []int) bool {
	for i := range a {
		if a[i] != 0 && b[i] == 0 {
			return false
		}
	}
	return true
}

// size is the number of substances in a sum.
func size(a []int) int {
	n := 0
	for _, x := range a {
		if x != 0 {
			n++
		}
	}
	return n
}

func dot(a, b []int) int {
	sum := 0
	for i := range a {
		sum += a[i] * b[i]
	}
	return sum
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// meaning says in words what a total counts, for the ones that a reader can see
// at once.
func meaning(total []int) string {
	switch side(total) {
	case "ATP + ADP":
		return "the adenosine group: the ten steps move phosphate on it and off it"
	case "NAD + NADH":
		return "the carrier of electrons: it is loaded and must be emptied by another path"
	case "phosphate + NADH":
		return "for each NADH that is made, one free phosphate goes into a sugar"
	case "2 glucose + 2 glucose 6-phosphate + 2 fructose 6-phosphate + 2 fructose 1,6-bisphosphate + dihydroxyacetone phosphate + glyceraldehyde 3-phosphate + 1,3-bisphosphoglycerate + 3-phosphoglycerate + 2-phosphoglycerate + phosphoenolpyruvate + pyruvate":
		return "the chains of three carbons: two in each sugar of six, one in each piece"
	}
	return ""
}

// equation writes a reaction from the change of each substance.
func equation(change []int) string {
	left, right := make([]int, len(change)), make([]int, len(change))
	for i, x := range change {
		left[i], right[i] = max(-x, 0), max(x, 0)
	}
	return side(left) + " -> " + side(right)
}

// side writes a sum of substances with their weights.
func side(weights []int) string {
	var terms []string
	for i, x := range weights {
		switch {
		case x == 1:
			terms = append(terms, substances[i].name)
		case x != 0:
			terms = append(terms, fmt.Sprintf("%d %s", x, substances[i].name))
		}
	}
	return strings.Join(terms, " + ")
}

// both writes one number when the two sides agree, and two when they do not.
func both(left, right int) string {
	if left == right {
		return strconv.Itoa(left)
	}
	return fmt.Sprintf("%d/%d", left, right)
}

func join(numbers []int) string {
	var s []string
	for _, x := range numbers {
		s = append(s, strconv.Itoa(x))
	}
	return strings.Join(s, " ")
}

func printTable(w io.Writer, rows [][]string) {
	t := tabwriter.NewWriter(w, 0, 0, 2, ' ', 0)
	for _, row := range rows {
		fmt.Fprintln(t, strings.Join(row, "\t"))
	}
	t.Flush()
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
