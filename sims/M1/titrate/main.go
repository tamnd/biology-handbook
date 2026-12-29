// Command titrate calculates the charge of an amino acid or a short peptide at
// each pH, and the pH at which the mean charge is zero. It is the simulation of
// M1, Chapter 2.
//
//	go run ./M1/titrate -out M1/titrate/out
//
// Each group of the chain holds a proton or has lost it. An acid group, such as
// a carboxyl group, has the charge 0 with its proton and -1 without it. A base
// group, such as an amino group, has the charge +1 with its proton and 0
// without it. The equation of Henderson and Hasselbalch gives the share of the
// molecules that have lost the proton of one group:
//
//	share = 1 / (1 + 10^(pKa - pH))
//
// The mean charge is the sum over all groups. It falls when the pH rises, so it
// is zero at one pH only, the isoelectric point. The groups do not feel each
// other in this model: each one keeps its pKa.
//
// It writes curves.csv (the charge of glycine and of the peptide against pH),
// groups.csv (the charge of each group of the peptide) and summary.json. With
// no -out it prints one line for the peptide.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "titrate:", err)
		os.Exit(1)
	}
}

// group is a part of the molecule that can lose a proton.
type group struct {
	name string
	pKa  float64
	base bool // +1 with its proton; an acid group has 0 with it
}

// The pKa values of the groups of a peptide. All but the one of arginine were
// measured in short peptides of alanine, at 25 °C in 0.1 M KCl (Thurlkill and
// co-workers 2006, thurlkill2006 in refs/). They leave out arginine. Its value
// is that of Fitch and co-workers 2015 (fitch2015).
var (
	aminoEnd    = group{"amino end", 8.00, true}
	carboxylEnd = group{"carboxyl end", 3.67, false}
	sideChains  = map[rune]group{
		'D': {"aspartate", 3.67, false},
		'E': {"glutamate", 4.25, false},
		'H': {"histidine", 6.54, true},
		'C': {"cysteine", 8.55, false},
		'Y': {"tyrosine", 9.84, false},
		'K': {"lysine", 10.40, true},
		'R': {"arginine", 13.8, true},
	}
)

const aminoAcids = "ACDEFGHIKLMNPQRSTVWY"

// glycine is the free amino acid and not a part of a chain, so its two groups
// have other values than the ends of a peptide: 2.34 and 9.60, from the Merck
// Index of 1996 as quoted by PubChem, compound 750.
var glycine = []group{{"carboxyl group", 2.34, false}, {"amino group", 9.60, true}}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("titrate", flag.ContinueOnError)
	fs.SetOutput(w)
	sequence := fs.String("sequence", "DRVYIHPF", "the peptide in one-letter code, from the amino end; the default is human angiotensin II")
	acids := fs.String("acids", "", "pKa values of acid groups, as 2.34,4.25; with -acids or -bases the program does not use -sequence")
	bases := fs.String("bases", "", "pKa values of base groups, as 9.60")
	pH := fs.Float64("ph", 7.4, "the pH of the printed line")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*pH >= 0 && *pH <= 14) {
		return errors.New("-ph must be from 0 to 14")
	}
	name := *sequence
	groups, err := peptide(*sequence)
	if *acids != "" || *bases != "" {
		name = "your groups"
		groups, err = ownGroups(*acids, *bases)
	}
	if err != nil {
		return err
	}
	point, err := isoelectric(groups)
	if err != nil {
		return err
	}
	if *out == "" {
		fmt.Fprintf(w, "%s: %d groups, isoelectric point %.2f, mean charge %+.2f at pH %g\n", name, len(groups), point, charge(groups, *pH), *pH)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := "# calculated: go run ./M1/titrate -sequence " + *sequence + " -out M1/titrate/out\n"
	if name != *sequence {
		comment = "# calculated: go run ./M1/titrate -acids " + *acids + " -bases " + *bases + " -out M1/titrate/out\n"
	}
	curves := [][]string{{"ph", "glycine_charge", "peptide_charge"}}
	table := [][]string{{"ph"}}
	for i, g := range groups {
		table[0] = append(table[0], fmt.Sprintf("%d %s", i+1, g.name))
	}
	for i := range 14*20 + 1 {
		at := float64(i) / 20
		curves = append(curves, []string{num(at), num(charge(glycine, at)), num(charge(groups, at))})
		row := []string{num(at)}
		for _, g := range groups {
			row = append(row, num(g.charge(at)))
		}
		table = append(table, row)
	}
	for file, rows := range map[string][][]string{"curves.csv": curves, "groups.csv": table} {
		if err := writeCSV(filepath.Join(*out, file), comment, rows); err != nil {
			return err
		}
	}
	glycinePoint, err := isoelectric(glycine)
	if err != nil {
		return err
	}
	list := []map[string]any{}
	for _, g := range groups {
		list = append(list, map[string]any{"group": g.name, "pka": g.pKa, "base": g.base})
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"calculated": true, "glycine_isoelectric_point": round(glycinePoint), "glycine_charge_at_ph_7.4": round(charge(glycine, 7.4)),
		"peptide": name, "peptide_groups": list, "peptide_isoelectric_point": round(point),
		"peptide_charge_at_ph_2": round(charge(groups, 2)), "peptide_charge_at_ph_7.4": round(charge(groups, 7.4)), "peptide_charge_at_ph_12": round(charge(groups, 12)),
	})
}

// withoutProton is the share of the molecules in which the group has lost its
// proton.
func (g group) withoutProton(pH float64) float64 { return 1 / (1 + math.Pow(10, g.pKa-pH)) }

// charge is the mean charge of one group.
func (g group) charge(pH float64) float64 {
	if g.base {
		return 1 - g.withoutProton(pH)
	}
	return -g.withoutProton(pH)
}

// charge is the mean charge of a molecule: the sum over its groups.
func charge(groups []group, pH float64) float64 {
	sum := 0.0
	for _, g := range groups {
		sum += g.charge(pH)
	}
	return sum
}

// isoelectric finds the pH at which the mean charge is zero. The charge falls
// all the way, so the program halves an interval of pH until it is as short as
// the digits permit. The point can lie outside 0 to 14 for odd groups.
func isoelectric(groups []group) (float64, error) {
	low, high := -20.0, 40.0
	if !(charge(groups, low) > 0 && charge(groups, high) < 0) {
		return 0, errors.New("a molecule needs an acid group and a base group to have an isoelectric point")
	}
	for range 100 {
		middle := (low + high) / 2
		if charge(groups, middle) > 0 {
			low = middle
		} else {
			high = middle
		}
	}
	return (low + high) / 2, nil
}

// peptide lists the groups of a chain: its two ends and the side chains that
// can gain or lose a proton.
func peptide(sequence string) ([]group, error) {
	if sequence == "" || len(sequence) > 100 {
		return nil, errors.New("-sequence must have from 1 to 100 letters")
	}
	groups := []group{aminoEnd}
	for _, letter := range sequence {
		if !strings.ContainsRune(aminoAcids, letter) {
			return nil, fmt.Errorf("%q is not the letter of an amino acid", letter)
		}
		if g, ok := sideChains[letter]; ok {
			groups = append(groups, g)
		}
	}
	return append(groups, carboxylEnd), nil
}

// ownGroups reads two lists of pKa values, with commas between them.
func ownGroups(acids, bases string) ([]group, error) {
	var groups []group
	for i, list := range []string{acids, bases} {
		if list == "" {
			continue
		}
		for _, s := range strings.Split(list, ",") {
			pKa, err := strconv.ParseFloat(strings.TrimSpace(s), 64)
			if err != nil || !(pKa >= -10 && pKa <= 20) {
				return nil, fmt.Errorf("%q is not a pKa from -10 to 20", s)
			}
			groups = append(groups, group{[]string{"acid", "base"}[i] + " " + num(pKa), pKa, i == 1})
		}
	}
	return groups, nil
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

// num writes a number with six significant digits. A value below 1e-12 is the
// rounding of a zero.
func num(x float64) string {
	if math.Abs(x) < 1e-12 {
		x = 0
	}
	return strconv.FormatFloat(x, 'g', 6, 64)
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
