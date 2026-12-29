// Command mwc calculates how much oxygen haemoglobin holds, with the two-state
// model of Monod, Wyman and Changeux (1965). It is the simulation of M1,
// Chapter 9.
//
//	go run ./M1/mwc -out M1/mwc/out
//
// A protein has n equal sites. The whole molecule is in one of two states: the
// tense state T holds the ligand weakly, with the dissociation constant KT, and
// the relaxed state R holds it tightly, with KR. All sites change together.
// With no ligand there are L molecules in T for each one in R. For the ligand x
// the two states then have the weights
//
//	R: (1 + x/KR)^n        T: L (1 + x/KT)^n
//
// In one state the sites do not feel each other: the share of bound sites is
// x/(KR + x) in R and x/(KT + x) in T. The whole curve is the mean of the two,
// by the weights. The curve is steep in the middle because ligand moves the
// molecules from T to R.
//
// The default numbers are for human haemoglobin and oxygen: n = 4, KR = 1.6 and
// KT = 128.8 mmHg, L = 70,000. Rapp and Yifrach (2017) fitted them to a curve of
// Imai (Table 1; rapp2017 in refs/).
//
// It writes curves.csv (the bound share, the share in R and the Hill slope),
// delivery.csv (the oxygen that leaves between lung and tissue) and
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
		fmt.Fprintln(os.Stderr, "mwc:", err)
		os.Exit(1)
	}
}

// protein holds the four numbers of the model. KT may be infinite, which means
// that T holds no ligand.
type protein struct {
	n      int
	l      float64
	kr, kt float64
}

// Round values of the oxygen pressure, chosen for this program, in mmHg.
const (
	lung    = 100.0
	resting = 40.0
	working = 20.0
)

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("mwc", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Int("n", 4, "the number of sites")
	l := fs.Float64("l", 70000, "L, the molecules in the tense state for each one in the relaxed state, with no ligand; 0 means no tense state")
	kr := fs.Float64("kr", 1.6, "the dissociation constant of the relaxed state, in mmHg for oxygen")
	kt := fs.Float64("kt", 128.8, "the dissociation constant of the tense state, not below -kr")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *n < 1 || *n > 100 {
		return errors.New("-n must be from 1 to 100")
	}
	if !(*l >= 0 && *l <= 1e15) || !(*kr > 0) || !(*kt >= *kr) || math.IsInf(*kr, 0) {
		return errors.New("-l must be from 0 to 1e15, -kr above 0 and -kt at least -kr")
	}
	p := protein{*n, *l, *kr, *kt}
	half := p.half()
	steepest, at := p.steepest()
	if *out == "" {
		fmt.Fprintf(w, "n=%d L=%g KR=%g KT=%g: half full at %.1f mmHg, Hill slope %.2f there and at most %.2f; full to %.1f%% at %g mmHg, %.1f%% at %g and %.1f%% at %g\n",
			p.n, p.l, p.kr, p.kt, half, p.slope(half), steepest, 100*p.bound(lung), lung, 100*p.bound(resting), resting, 100*p.bound(working), working)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# calculated: go run ./M1/mwc -n %d -l %g -kr %g -kt %g -out M1/mwc/out\n", p.n, p.l, p.kr, p.kt)
	// The curve of a protein with one state and the same half point, a
	// hyperbola, for the comparison.
	single := protein{p.n, 0, half, half}
	curves := [][]string{{"oxygen_mmhg", "bound_share", "relaxed_only", "tense_only", "one_state_same_half", "share_relaxed", "hill_slope"}}
	for i := 1; i <= 240; i++ {
		x := float64(i) / 2
		curves = append(curves, []string{num(x), num(p.bound(x)), num(x / (p.kr + x)), num(x / (p.kt + x)), num(single.bound(x)), num(p.relaxed(x)), num(p.slope(x))})
	}
	delivery := [][]string{{"protein", "at_lung", "at_resting_tissue", "at_working_muscle", "given_at_rest", "given_at_work"}}
	for _, c := range []struct {
		name string
		p    protein
	}{{"two states", p}, {"one state with the same half point", single}, {"relaxed state only", protein{p.n, 0, p.kr, p.kt}}} {
		a, b, d := c.p.bound(lung), c.p.bound(resting), c.p.bound(working)
		delivery = append(delivery, []string{c.name, num(a), num(b), num(d), num(a - b), num(a - d)})
	}
	for name, rows := range map[string][][]string{"curves.csv": curves, "delivery.csv": delivery} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"calculated": true, "sites": p.n, "l": p.l, "kr_mmhg": p.kr, "kt_mmhg": p.kt,
		"half_full_at_mmhg": round(half), "hill_slope_at_half": round(p.slope(half)), "largest_hill_slope": round(steepest), "largest_hill_slope_at_mmhg": round(at),
		"bound_at_100_mmhg": round(p.bound(lung)), "bound_at_40_mmhg": round(p.bound(resting)), "bound_at_20_mmhg": round(p.bound(working)),
		"given_from_100_to_40": round(p.bound(lung) - p.bound(resting)), "given_from_100_to_20": round(p.bound(lung) - p.bound(working)),
		"one_state_given_from_100_to_20": round(single.bound(lung) - single.bound(working)),
		"share_relaxed_at_100_mmhg":      round(p.relaxed(lung)), "share_relaxed_at_20_mmhg": round(p.relaxed(working)),
	})
}

// relaxed is the share of the molecules in the state R when the ligand is x.
func (p protein) relaxed(x float64) float64 {
	// The weight of T divided by the weight of R.
	tense := p.l * math.Pow((1+x/p.kt)/(1+x/p.kr), float64(p.n))
	return 1 / (1 + tense)
}

// bound is the share of all sites that hold a ligand.
func (p protein) bound(x float64) float64 {
	r := p.relaxed(x)
	return r*x/(p.kr+x) + (1-r)*x/(p.kt+x)
}

// slope is the Hill slope at x: the slope of ln(Y/(1 - Y)) against ln x, where
// Y is the bound share. Let m be the mean number of ligands on a molecule and v
// the variance of this number. Then the slope is n v/(m (n - m)). If all sites
// are filled at once, a molecule has 0 or n ligands and v is m (n - m), the
// largest variance that is possible. So the slope is at most n. If the sites do
// not feel each other, the slope is 1.
func (p protein) slope(x float64) float64 {
	n, r := float64(p.n), p.relaxed(x)
	inR, inT := x/(p.kr+x), x/(p.kt+x)
	// Inside each state the number is binomial. Between the states the means
	// n inR and n inT differ, and this adds the last part.
	v := n*r*inR*(1-inR) + n*(1-r)*inT*(1-inT) + n*n*r*(1-r)*(inR-inT)*(inR-inT)
	m := n * p.bound(x)
	return n * v / (m * (n*r*(1-inR) + n*(1-r)*(1-inT)))
}

// half is the ligand at which half of the sites are full. The bound share rises
// all the way, and the half point lies between KR and KT.
func (p protein) half() float64 {
	low, high := p.kr, p.kt
	if math.IsInf(high, 0) {
		for high = 2 * p.kr; p.bound(high) < 0.5; high *= 2 {
		}
	}
	for range 200 {
		if middle := (low + high) / 2; p.bound(middle) < 0.5 {
			low = middle
		} else {
			high = middle
		}
	}
	return (low + high) / 2
}

// steepest looks for the largest Hill slope on a fine grid around the half
// point, 1,000 steps for each factor of ten. It gives the slope and its x.
func (p protein) steepest() (slope, x float64) {
	half := p.half()
	for i := -3000; i <= 3000; i++ {
		at := half * math.Pow(10, float64(i)/1000)
		if s := p.slope(at); s > slope {
			slope, x = s, at
		}
	}
	return slope, x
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
