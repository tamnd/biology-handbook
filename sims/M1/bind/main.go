// Command bind calculates how much of a protein is bound to its partner, with
// the exact quadratic equation. It is the simulation of M1, Chapter 8.
//
//	go run ./M1/bind -out M1/bind/out
//
// One protein molecule P binds one partner molecule L, the ligand:
//
//	P + L <-> PL    Kd = [P][L]/[PL]
//
// You know the two totals that you put into the tube, and not what stays free.
// With the totals p and l and the complex c, the free amounts are p - c and
// l - c. So c is a root of the quadratic equation
//
//	c*c - (p + l + Kd)*c + p*l = 0
//
// Only the smaller root lies between zero and the smaller total. When there is
// little protein, almost no ligand is used up, and the share of bound
// protein is the hyperbola l/(Kd + l).
//
// The numbers are made up, in micromolar (µM). The program writes curves.csv
// (the bound share against the total ligand for three amounts of protein),
// half.csv (the total ligand at which half of the protein is bound) and
// summary.json. With no -out it prints one line.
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
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "bind:", err)
		os.Exit(1)
	}
}

// proteins are the total amounts of protein of the three curves, as multiples
// of Kd.
var proteins = []float64{0.01, 1, 10}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("bind", flag.ContinueOnError)
	fs.SetOutput(w)
	kd := fs.Float64("kd", 1, "the dissociation constant, in µM")
	protein := fs.Float64("protein", 1, "the total protein of the printed line, in µM")
	ligand := fs.Float64("ligand", 1, "the total ligand of the printed line, in µM")
	out := fs.String("out", "", "the folder for the output of the three curves; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	for _, x := range []float64{*kd, *protein, *ligand} {
		if !(x >= 1e-9 && x <= 1e9) {
			return errors.New("-kd, -protein and -ligand must be from 1e-9 to 1e9")
		}
	}
	if *out == "" {
		c := complex(*protein, *ligand, *kd)
		fmt.Fprintf(w, "Kd %g µM, protein %g µM, ligand %g µM: complex %.4g µM, %.1f%% of the protein is bound (the hyperbola says %.1f%%); half is bound at %.4g µM of ligand\n",
			*kd, *protein, *ligand, c, 100*c / *protein, 100*hyperbola(*ligand, *kd), halfPoint(*protein, *kd))
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# calculated from made-up numbers: go run ./M1/bind -kd %g -out M1/bind/out\n", *kd)
	curves := [][]string{{"total_ligand", "hyperbola"}}
	half := [][]string{{"total_protein", "total_ligand_at_half", "free_ligand_at_half", "bound_share_at_ligand_kd"}}
	for _, m := range proteins {
		p := m * *kd
		curves[0] = append(curves[0], "bound_share_protein_"+num(p), "free_ligand_protein_"+num(p))
		l := halfPoint(p, *kd)
		half = append(half, []string{num(p), num(l), num(l - complex(p, l, *kd)), num(complex(p, *kd, *kd) / p)})
	}
	// 40 steps for each factor of ten, from Kd/1000 to 1000 Kd.
	for i := range 6*40 + 1 {
		l := *kd * math.Pow(10, float64(i)/40-3)
		row := []string{num(l), num(hyperbola(l, *kd))}
		for _, m := range proteins {
			c := complex(m**kd, l, *kd)
			row = append(row, num(c/(m**kd)), num(l-c))
		}
		curves = append(curves, row)
	}
	for name, rows := range map[string][][]string{"curves.csv": curves, "half.csv": half} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	summary := map[string]any{"calculated": true, "made_up_numbers": true, "kd": *kd}
	for _, m := range proteins {
		p := m * *kd
		summary["ligand_at_half_protein_"+num(p)] = round(halfPoint(p, *kd))
		summary["bound_share_at_ligand_kd_protein_"+num(p)] = round(complex(p, *kd, *kd) / p)
	}
	return writeJSON(filepath.Join(*out, "summary.json"), summary)
}

// complex is the amount of protein with its ligand, from the two totals. The
// smaller root of the quadratic equation is (b - sqrt(b*b - 4*p*l))/2, with
// b = p + l + kd. This form takes away two numbers that can be almost equal and
// loses digits. The form below is the same root, multiplied above and below by
// b + sqrt(b*b - 4*p*l), and it only adds.
func complex(p, l, kd float64) float64 {
	b := p + l + kd
	return 2 * p * l / (b + math.Sqrt(b*b-4*p*l))
}

// hyperbola is the bound share when the ligand that is bound is too little to
// count.
func hyperbola(l, kd float64) float64 { return l / (kd + l) }

// halfPoint is the total ligand at which half of the protein is bound. Then the
// free protein and the complex are equal, so the free ligand is Kd. The bound
// ligand is half of the protein, and the total is the sum.
func halfPoint(p, kd float64) float64 { return kd + p/2 }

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
