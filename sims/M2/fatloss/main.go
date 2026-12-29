// Command fatloss follows the atoms of a fat that is burned with oxygen. It is
// the simulation of M2, Chapter 11.
//
//	go run ./M2/fatloss -out M2/fatloss/out
//
// It is a balance of atoms. It knows nothing about a body, and it gives no
// advice on weight or diet.
//
// The fat C55H104O6 stands for the mixture of human body fat (Meerman and Brown
// 2014). The program finds the smallest whole numbers in
//
//	a fat + b O2 -> c CO2 + d H2O
//
// and from them the masses for 10 kg of fat. Then it asks where the fat's own
// atoms go. All its carbon leaves in carbon dioxide and all its hydrogen in
// water. Its oxygen can go to both, and a rule must divide it. The default rule is
// that of Meerman and Brown: two of three atoms go to carbon dioxide and one of
// three to water.
//
// The program calculates with whole numbers and fractions and rounds only when it
// prints.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math/big"
	"os"
	"path/filepath"
	"regexp"
	"strconv"
	"text/tabwriter"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "fatloss:", err)
		os.Exit(1)
	}
}

// molecule counts the atoms of carbon, hydrogen and oxygen.
type molecule struct{ c, h, o int64 }

var (
	oxygen        = molecule{0, 0, 2}
	carbonDioxide = molecule{1, 0, 2}
	water         = molecule{0, 2, 1}
)

// The standard atomic weights, shortened to a few digits as IUPAC does, in
// thousandths: 12.011, 1.008 and 15.999.
const (
	weightC = 12011
	weightH = 1008
	weightO = 15999
)

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("fatloss", flag.ContinueOnError)
	fs.SetOutput(w)
	formula := fs.String("fat", "C55H104O6", "the formula of the fat, with C, H and O")
	kgFlag := fs.String("kg", "10", "the mass of the fat, in kg")
	ruleFlag := fs.String("rule", "2/3", "the share of the fat's own oxygen atoms that go to carbon dioxide; the rest go to water")
	out := fs.String("out", "", "the folder for the files; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	fat, err := parse(*formula)
	if err != nil {
		return err
	}
	kg, ok := new(big.Rat).SetString(*kgFlag)
	if !ok || kg.Sign() <= 0 {
		return errors.New("-kg must be a number above 0")
	}
	rule, ok := new(big.Rat).SetString(*ruleFlag)
	if !ok || rule.Sign() < 0 || rule.Cmp(big.NewRat(1, 1)) > 0 {
		return errors.New("-rule must be a share from 0 to 1")
	}
	n, err := burn(fat)
	if err != nil {
		return err
	}

	fmt.Fprintf(w, "The balanced equation\n\n%s%s + %sO2 -> %sCO2 + %sH2O\n\n", times(n.fat), *formula, times(n.o2), times(n.co2), times(n.h2o))
	t := tabwriter.NewWriter(w, 0, 0, 3, ' ', 0)
	fmt.Fprintln(t, "atoms\tC\tH\tO")
	left, right := n.atoms(fat)
	fmt.Fprintf(t, "before\t%d\t%d\t%d\nafter\t%d\t%d\t%d\n", left.c, left.h, left.o, right.c, right.h, right.o)
	t.Flush()

	all := new(big.Rat).Mul(whole(n.fat), whole(fat.weight()))
	mass := func(count int64, m molecule) *big.Rat {
		x := new(big.Rat).Mul(whole(count), whole(m.weight()))
		return x.Mul(x.Quo(x, all), kg)
	}
	o2, co2, h2o := mass(n.o2, oxygen), mass(n.co2, carbonDioxide), mass(n.h2o, water)
	fmt.Fprintf(w, "\nThe masses\n\nin:   %s kg of fat and %s kg of oxygen\nout:  %s kg of carbon dioxide and %s kg of water\n", decimal(kg), decimal(o2), decimal(co2), decimal(h2o))

	mine := shareInCO2(fat, rule)
	rest := new(big.Rat).Sub(whole(1), mine)
	fmt.Fprintf(w, "\nWhere the fat's own mass goes, when %s of its oxygen atoms go to carbon dioxide\n\ncarbon dioxide:  %s, or %s kg\nwater:           %s, or %s kg\n",
		rule.RatString(), percent(mine), decimal(new(big.Rat).Mul(mine, kg)), percent(rest), decimal(new(big.Rat).Mul(rest, kg)))

	// How much hangs on the rule.
	fmt.Fprint(w, "\nHow much hangs on the rule for the oxygen\n\n")
	rules := []struct {
		name  string
		share *big.Rat
	}{
		{"all of it to water", whole(0)},
		{"two of three atoms to carbon dioxide", big.NewRat(2, 3)},
		{"as in the products", big.NewRat(2*n.co2, 2*n.co2+n.h2o)},
		{"all of it to carbon dioxide", whole(1)},
	}
	fmt.Fprintln(t, "rule\tcarbon dioxide\twater")
	rows := [][]string{{"rule", "share_of_oxygen_to_co2", "percent_of_fat_in_co2", "percent_of_fat_in_water"}}
	for _, r := range rules {
		in := shareInCO2(fat, r.share)
		rest := new(big.Rat).Sub(whole(1), in)
		fmt.Fprintf(t, "%s\t%s\t%s\n", r.name, percent(in), percent(rest))
		rows = append(rows, []string{r.name, r.share.RatString(), hundred(in).FloatString(2), hundred(rest).FloatString(2)})
	}
	t.Flush()
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# calculated: go run ./M2/fatloss -fat %s -kg %s -rule %s -out M2/fatloss/out\n", *formula, kg.RatString(), rule.RatString())
	masses := [][]string{
		{"substance", "side", "molecules", "kg", "kg_from_the_fat"},
		{*formula, "in", num(n.fat), kg.FloatString(4), kg.FloatString(4)},
		{"O2", "in", num(n.o2), o2.FloatString(4), "0.0000"},
		{"CO2", "out", num(n.co2), co2.FloatString(4), new(big.Rat).Mul(mine, kg).FloatString(4)},
		{"H2O", "out", num(n.h2o), h2o.FloatString(4), new(big.Rat).Mul(rest, kg).FloatString(4)},
	}
	for name, rows := range map[string][][]string{"masses.csv": masses, "rules.csv": rows} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"calculated": true, "fat": *formula, "rule": rule.RatString(),
		"molecules_fat": n.fat, "molecules_o2": n.o2, "molecules_co2": n.co2, "molecules_h2o": n.h2o,
		"kg_fat": decimal(kg), "kg_o2": decimal(o2), "kg_co2": decimal(co2), "kg_h2o": decimal(h2o),
		"percent_of_fat_in_co2": hundred(mine).FloatString(2), "percent_of_fat_in_water": hundred(rest).FloatString(2),
	})
}

var shape = regexp.MustCompile(`^C(\d*)H(\d*)O(\d*)$`)

// parse reads a formula such as C55H104O6.
func parse(formula string) (molecule, error) {
	m := shape.FindStringSubmatch(formula)
	if m == nil {
		return molecule{}, fmt.Errorf("%q is not a formula such as C55H104O6", formula)
	}
	var n [3]int64
	for i, digits := range m[1:] {
		n[i] = 1
		if digits != "" {
			x, err := strconv.ParseInt(digits, 10, 64)
			if err != nil || x < 1 || x > 10000 {
				return molecule{}, fmt.Errorf("%q has a number outside 1 to 10000", formula)
			}
			n[i] = x
		}
	}
	return molecule{n[0], n[1], n[2]}, nil
}

// numbers are the molecules in the balanced equation.
type numbers struct{ fat, o2, co2, h2o int64 }

// burn balances the equation. One molecule CcHhOo gives c CO2 and h/2 H2O. They
// hold 2c + h/2 atoms of oxygen, and o of them were in the fat. So 4 molecules
// need 4c + h - 2o molecules of O2. The program then divides all four numbers by
// their largest common divisor.
func burn(m molecule) (numbers, error) {
	n := numbers{4, 4*m.c + m.h - 2*m.o, 4 * m.c, 2 * m.h}
	if n.o2 <= 0 {
		return n, errors.New("this molecule needs no oxygen to become carbon dioxide and water")
	}
	g := gcd(gcd(n.fat, n.o2), gcd(n.co2, n.h2o))
	return numbers{n.fat / g, n.o2 / g, n.co2 / g, n.h2o / g}, nil
}

// atoms counts the atoms on both sides of the equation.
func (n numbers) atoms(fat molecule) (left, right molecule) {
	left = molecule{n.fat * fat.c, n.fat * fat.h, n.fat*fat.o + n.o2*oxygen.o}
	right = molecule{n.co2 * carbonDioxide.c, n.h2o * water.h, n.co2*carbonDioxide.o + n.h2o*water.o}
	return left, right
}

// weight is the mass of one molecule, in thousandths of a dalton.
func (m molecule) weight() int64 { return m.c*weightC + m.h*weightH + m.o*weightO }

// shareInCO2 is the share of the fat's own mass that leaves in carbon dioxide:
// all its carbon, and the share of its oxygen that the rule gives.
func shareInCO2(fat molecule, rule *big.Rat) *big.Rat {
	x := new(big.Rat).Mul(whole(fat.o*weightO), rule)
	x.Add(x, whole(fat.c*weightC))
	return x.Quo(x, whole(fat.weight()))
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func whole(n int64) *big.Rat        { return big.NewRat(n, 1) }
func num(n int64) string            { return strconv.FormatInt(n, 10) }
func hundred(x *big.Rat) *big.Rat   { return new(big.Rat).Mul(x, whole(100)) }
func percent(share *big.Rat) string { return hundred(share).FloatString(1) + "%" }

// times writes the number before a formula, and nothing for 1.
func times(n int64) string {
	if n == 1 {
		return ""
	}
	return num(n) + " "
}

// decimal writes a mass with two digits after the point, or a whole number.
func decimal(x *big.Rat) string {
	if x.IsInt() {
		return x.RatString()
	}
	return x.FloatString(2)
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
