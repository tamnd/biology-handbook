// Command yield counts the ATP that a cell can make from one glucose. It is the
// simulation of M2, Chapter 7.
//
//	go run ./M2/yield -out M2/yield/out
//
// Glucose is burned in three stages, and each one loads carriers with electrons.
// The respiratory chain uses the electrons of a carrier to move protons out of
// the matrix. The protons come back through ATP synthase, and it makes ATP. So
//
//	ATP from the chain = protons moved out / protons for one ATP
//
// Two of the NADH are made in the cytosol. Their electrons get into the matrix
// by one of two shuttles. One hands them over as NADH, the other as FADH2.
//
// The program prints the count with 4 protons for each ATP, the old count with
// 3 and 2 ATP for each carrier, and the count from the ring of ATP synthase: a
// ring of n parts lets n protons through for each full turn, a turn makes 3 ATP,
// and 1 proton more brings phosphate and ADP in and ATP out. A last table takes
// a leak into account. All numbers are fractions, so nothing is rounded before it
// is printed.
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
	"strconv"
	"text/tabwriter"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "yield:", err)
		os.Exit(1)
	}
}

// stage is what one part of the burning of one glucose gives.
type stage struct {
	name    string
	atp     int64 // made with no proton; the GTP of the citric acid cycle counts as ATP
	cytosol int64 // NADH in the cytosol
	nadh    int64 // NADH in the matrix
	fadh2   int64
}

var stages = []stage{
	{"glycolysis", 2, 2, 0, 0},
	{"pyruvate to acetyl-CoA, twice", 0, 0, 2, 0},
	{"citric acid cycle, two turns", 2, 0, 6, 2},
}

// shuttles are the two ways for the electrons of the cytosol.
var shuttles = []struct {
	name    string
	asFADH2 bool
}{
	{"malate-aspartate shuttle", false},
	{"glycerol 3-phosphate shuttle", true},
}

// leaks are the rows of the last table, in percent.
var leaks = []int64{0, 5, 10, 20, 30, 50}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("yield", flag.ContinueOnError)
	fs.SetOutput(w)
	nadh := fs.Int64("nadh", 10, "the protons moved for one NADH of the matrix")
	fadh2 := fs.Int64("fadh2", 6, "the protons moved for one FADH2")
	perATP := fs.Int64("atp", 4, "the protons for one ATP, transport included, in the count with whole numbers")
	ring := fs.Int64("ring", 8, "the number of parts in the ring of ATP synthase")
	transport := fs.Int64("transport", 1, "the protons for the transport of one ATP, in the count from the ring")
	leakFlag := fs.String("leak", "0", "the share of the protons that come back without ATP synthase, as 0.2 or 1/5")
	out := fs.String("out", "", "the folder for the files; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	for _, x := range []int64{*nadh, *fadh2, *perATP, *ring} {
		if x < 1 || x > 1000 {
			return errors.New("-nadh, -fadh2, -atp and -ring must be from 1 to 1000")
		}
	}
	if *transport < 0 || *transport > 1000 {
		return errors.New("-transport must be from 0 to 1000")
	}
	leak, ok := new(big.Rat).SetString(*leakFlag)
	if !ok || leak.Sign() < 0 || leak.Cmp(whole(1)) > 0 {
		return errors.New("-leak must be a share from 0 to 1")
	}

	fmt.Fprint(w, "What one glucose gives\n\n")
	t := tabwriter.NewWriter(w, 0, 0, 3, ' ', 0)
	fmt.Fprintln(t, "stage\tATP or GTP\tNADH, cytosol\tNADH, matrix\tFADH2")
	for _, s := range append(stages, total()) {
		fmt.Fprintf(t, "%s\t%d\t%d\t%d\t%d\n", s.name, s.atp, s.cytosol, s.nadh, s.fadh2)
	}
	t.Flush()

	four := whole(*perATP)
	fromRing := protonsForATP(*ring, *transport)
	counts := []struct {
		key, name string
		forNADH   *big.Rat // ATP for one NADH
		forFADH2  *big.Rat
	}{
		{"whole_protons", fmt.Sprintf("%d protons for one ATP", *perATP), ratio(*nadh, four, leak), ratio(*fadh2, four, leak)},
		{"ring", fmt.Sprintf("ring of %d: %d/3 + %d = %s protons", *ring, *ring, *transport, decimal(fromRing)), ratio(*nadh, fromRing, leak), ratio(*fadh2, fromRing, leak)},
		{"old", "the old whole numbers", whole(3), whole(2)},
	}
	fmt.Fprintf(w, "\nATP for one glucose. One NADH moves %d protons and one FADH2 moves %d. The leak is %s%%, and the old count knows no leak.\n\n", *nadh, *fadh2, decimal(mul(leak, whole(100))))
	fmt.Fprintf(t, "count\tfor NADH\tfor FADH2\t%s\t%s\n", shuttles[1].name, shuttles[0].name)
	rows := [][]string{{"count", "atp_for_nadh", "atp_for_fadh2", "atp_glycerol_phosphate_shuttle", "atp_malate_aspartate_shuttle"}}
	summary := map[string]any{"calculated": true, "protons_for_nadh": *nadh, "protons_for_fadh2": *fadh2, "protons_for_atp": *perATP,
		"ring": *ring, "protons_for_atp_from_ring": decimal(fromRing), "leak": decimal(leak)}
	for _, c := range counts {
		low, high := glucose(c.forNADH, c.forFADH2, true), glucose(c.forNADH, c.forFADH2, false)
		row := []string{c.name, decimal(c.forNADH), decimal(c.forFADH2), decimal(low), decimal(high)}
		fmt.Fprintf(t, "%s\t%s\t%s\t%s\t%s\n", row[0], row[1], row[2], row[3], row[4])
		rows = append(rows, append([]string{c.key}, row[1:]...))
		summary[c.key] = map[string]string{"for_nadh": row[1], "for_fadh2": row[2], "glycerol_phosphate_shuttle": row[3], "malate_aspartate_shuttle": row[4]}
	}
	t.Flush()

	fmt.Fprint(w, "\nATP for one glucose when a share of the protons leaks back\n\n")
	fmt.Fprintf(t, "leak\t%d protons, glycerol\t%d protons, malate\tring of %d, glycerol\tring of %d, malate\n", *perATP, *perATP, *ring, *ring)
	leakRows := [][]string{{"leak_percent", "whole_protons_glycerol_phosphate", "whole_protons_malate_aspartate", "ring_glycerol_phosphate", "ring_malate_aspartate"}}
	for _, p := range leaks {
		lost := big.NewRat(p, 100)
		row := []string{strconv.FormatInt(p, 10)}
		for _, protons := range []*big.Rat{four, fromRing} {
			n, f := ratio(*nadh, protons, lost), ratio(*fadh2, protons, lost)
			row = append(row, decimal(glucose(n, f, true)), decimal(glucose(n, f, false)))
		}
		fmt.Fprintf(t, "%s%%\t%s\t%s\t%s\t%s\n", row[0], row[1], row[2], row[3], row[4])
		leakRows = append(leakRows, row)
	}
	t.Flush()
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# calculated: go run ./M2/yield -nadh %d -fadh2 %d -atp %d -ring %d -transport %d -leak %s -out M2/yield/out\n", *nadh, *fadh2, *perATP, *ring, *transport, leak.RatString())
	for name, rows := range map[string][][]string{"counts.csv": rows, "leak.csv": leakRows} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), summary)
}

// total adds up the stages.
func total() stage {
	sum := stage{name: "sum"}
	for _, s := range stages {
		sum.atp += s.atp
		sum.cytosol += s.cytosol
		sum.nadh += s.nadh
		sum.fadh2 += s.fadh2
	}
	return sum
}

// protonsForATP is what one ATP costs when a full turn of the ring makes 3 ATP.
func protonsForATP(ring, transport int64) *big.Rat {
	return new(big.Rat).Add(big.NewRat(ring, 3), whole(transport))
}

// ratio is the ATP for one carrier: the protons that it moves, without the ones
// that leak back, divided by the protons for one ATP.
func ratio(moved int64, forATP, leak *big.Rat) *big.Rat {
	useful := mul(whole(moved), new(big.Rat).Sub(whole(1), leak))
	return useful.Quo(useful, forATP)
}

// glucose is the ATP for one glucose, when the electrons of the cytosol reach
// the chain as NADH or as FADH2.
func glucose(forNADH, forFADH2 *big.Rat, asFADH2 bool) *big.Rat {
	s := total()
	nadh, fadh2 := s.nadh, s.fadh2
	if asFADH2 {
		fadh2 += s.cytosol
	} else {
		nadh += s.cytosol
	}
	sum := whole(s.atp)
	sum.Add(sum, mul(whole(nadh), forNADH))
	return sum.Add(sum, mul(whole(fadh2), forFADH2))
}

func whole(n int64) *big.Rat     { return big.NewRat(n, 1) }
func mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }

// decimal writes a whole number as it is, and any other number with the digits
// that it needs, but not more than two.
func decimal(x *big.Rat) string {
	f, _ := strconv.ParseFloat(x.FloatString(2), 64)
	return strconv.FormatFloat(f, 'f', -1, 64)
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
