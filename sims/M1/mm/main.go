// Command mm follows an enzyme, its substrate, their complex and the product in
// time. It is the simulation of M1, Chapter 11.
//
//	go run ./M1/mm -out M1/mm/out
//
// The enzyme E binds the substrate S, and the complex ES falls apart in one of
// two ways, back to E and S or on to E and the product P:
//
//	E + S <-> ES -> E + P
//
// The three rate constants are k1 for the binding, kback for the way back and
// kcat for the step to the product. The rate of each step is its constant times
// the amounts of what goes in. The program solves these equations with the
// package lib/ode and does not use the law of Michaelis and Menten.
//
// That law follows when the amount of the complex hardly changes:
//
//	rate = Vmax S/(Km + S), with Vmax = kcat times the total enzyme
//	and Km = (kback + kcat)/k1
//
// The program compares it with the full equations. The numbers are made up and
// belong to no enzyme. Amounts are in micromolar (µM) and times in seconds.
//
// It writes course.csv (the four amounts in time), start.csv (the first 0.1 s),
// rates.csv (the rate against the substrate, for little and for much enzyme)
// and summary.json. With no -out it prints one line.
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

	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "mm:", err)
		os.Exit(1)
	}
}

// reaction holds the three rate constants and the two amounts at the start,
// when nothing is bound and there is no product.
type reaction struct {
	k1                float64 // for each µM and second
	kback, kcat       float64 // for each second
	enzyme, substrate float64 // µM
}

// The places of the four amounts in a state.
const (
	freeE = iota
	freeS
	boundES
	madeP
)

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("mm", flag.ContinueOnError)
	fs.SetOutput(w)
	k1 := fs.Float64("k1", 1, "the rate constant of binding, for each µM and second")
	kback := fs.Float64("kback", 15, "the rate constant of the way back, for each second")
	kcat := fs.Float64("kcat", 5, "the turnover number, for each second")
	enzyme := fs.Float64("enzyme", 1, "the total enzyme, in µM")
	substrate := fs.Float64("substrate", 100, "the substrate at the start, in µM")
	seconds := fs.Float64("seconds", 60, "the time to follow")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	for _, x := range []float64{*k1, *kcat, *enzyme, *substrate, *seconds} {
		if !(x >= 1e-6 && x <= 1e6) {
			return errors.New("-k1, -kcat, -enzyme, -substrate and -seconds must be from 1e-6 to 1e6")
		}
	}
	if !(*kback >= 0 && *kback <= 1e6) {
		return errors.New("-kback must be from 0 to 1e6")
	}
	r := reaction{*k1, *kback, *kcat, *enzyme, *substrate}
	if r.steps(*seconds) > 2e7 {
		return errors.New("this needs more than 20 million steps: take a shorter time or slower rates")
	}
	peak, s := r.steady()
	law := r.law(r.substrate)
	course := r.follow(*seconds, 300)
	last := course[len(course)-1].Y
	if *out == "" {
		fmt.Fprintf(w, "Km %.4g µM, Vmax %.4g µM/s: the full equations give %.4g µM/s once the complex has formed, the law gives %.4g; after %g s %.4g µM of product and %.4g µM of free substrate\n",
			r.km(), r.vmax(), peak, law, *seconds, last[madeP], last[freeS])
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./M1/mm -k1 %g -kback %g -kcat %g -enzyme %g -substrate %g -seconds %g -out M1/mm/out\n",
		r.k1, r.kback, r.kcat, r.enzyme, r.substrate, *seconds)
	header := []string{"seconds", "free_enzyme", "free_substrate", "complex", "product", "rate", "rate_of_the_law"}
	table := func(points []ode.Point) [][]string {
		rows := [][]string{header}
		for _, p := range points {
			rows = append(rows, []string{num(p.T), num(p.Y[freeE]), num(p.Y[freeS]), num(p.Y[boundES]), num(p.Y[madeP]), num(r.kcat * p.Y[boundES]), num(r.law(p.Y[freeS]))})
		}
		return rows
	}
	// The law takes the substrate that was put in. The full equations are read
	// when the complex is at its peak.
	rates := [][]string{{"substrate", "law_share_of_vmax", "little_enzyme_share_of_vmax", "much_enzyme_share_of_vmax"}}
	much := r.km() // as much enzyme as Km
	for _, m := range []float64{0.1, 0.25, 0.5, 1, 2, 4, 8, 16} {
		row := []string{num(m * r.km()), num(m / (1 + m))}
		for _, e := range []float64{r.enzyme, much} {
			one := r
			one.enzyme, one.substrate = e, m*r.km()
			rate, _ := one.steady()
			row = append(row, num(rate/one.vmax()))
		}
		rates = append(rates, row)
	}
	for name, rows := range map[string][][]string{"course.csv": table(course), "start.csv": table(r.follow(0.1, 100)), "rates.csv": rates} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "km": round(r.km()), "vmax": round(r.vmax()), "much_enzyme": much,
		"rate_when_the_complex_has_formed": round(peak), "free_substrate_then": round(s), "rate_of_the_law_at_the_start": round(law),
		"seconds_to_half_of_the_product": round(halfTime(course, r.substrate/2)), "seconds": *seconds, "product_at_the_end": round(last[madeP]), "free_substrate_at_the_end": round(last[freeS]),
		"largest_drift_of_the_totals": r.drift(course),
	})
}

// change gives the rates of change of the four amounts.
func (r reaction) change(_ float64, y []float64) []float64 {
	bind := r.k1 * y[freeE] * y[freeS]
	back := r.kback * y[boundES]
	turn := r.kcat * y[boundES]
	return []float64{back + turn - bind, back - bind, bind - back - turn, turn}
}

// steps is the number of steps that the solver needs for a time. The complex
// answers with a rate of at most k1 (enzyme + substrate) + kback + kcat, and
// a step is a tenth of the time that belongs to this rate.
func (r reaction) steps(seconds float64) float64 {
	return math.Ceil(10 * seconds * (r.k1*(r.enzyme+r.substrate) + r.kback + r.kcat))
}

// follow solves the equations and gives the start and n further points at equal
// distances in time.
func (r reaction) follow(seconds float64, n int) []ode.Point {
	each := max(1, int(math.Ceil(r.steps(seconds)/float64(n))))
	all := ode.Solve(r.change, 0, []float64{r.enzyme, r.substrate, 0, 0}, seconds, n*each)
	points := make([]ode.Point, 0, n+1)
	for i := 0; i <= n; i++ {
		points = append(points, all[i*each])
	}
	return points
}

func (r reaction) km() float64   { return (r.kback + r.kcat) / r.k1 }
func (r reaction) vmax() float64 { return r.kcat * r.enzyme }

// law is the rate that Michaelis and Menten give for the free substrate s.
func (r reaction) law(s float64) float64 { return r.vmax() * s / (r.km() + s) }

// steady starts with free enzyme and goes on until the complex stops growing.
// It gives the rate at which product is made at this moment, and the free
// substrate that is left. A person who measures a starting rate sees this rate.
func (r reaction) steady() (rate, substrate float64) {
	h := 1 / r.steps(1)
	y := []float64{r.enzyme, r.substrate, 0, 0}
	for {
		next := ode.Step(r.change, 0, y, h)
		now, then := r.change(0, y)[boundES], r.change(0, next)[boundES]
		if then <= 0 {
			// The growth passes zero inside this step. Take the part of the
			// step up to that point, on a straight line.
			y = ode.Step(r.change, 0, y, h*now/(now-then))
			return r.kcat * y[boundES], y[freeS]
		}
		y = next
	}
}

// halfTime is the time at which the product reaches an amount, on the straight
// line between two points of the course. It is 0 if the course is too short.
func halfTime(course []ode.Point, amount float64) float64 {
	for i := 1; i < len(course); i++ {
		a, b := course[i-1], course[i]
		if b.Y[madeP] >= amount {
			return a.T + (b.T-a.T)*(amount-a.Y[madeP])/(b.Y[madeP]-a.Y[madeP])
		}
	}
	return 0
}

// drift is the largest error of the two totals over all points, as a share of
// the total: the enzyme, free and bound, and the substrate, free, bound or made
// into product.
func (r reaction) drift(points []ode.Point) float64 {
	worst := 0.0
	for _, p := range points {
		e := math.Abs((p.Y[freeE]+p.Y[boundES])/r.enzyme - 1)
		s := math.Abs((p.Y[freeS]+p.Y[boundES]+p.Y[madeP])/r.substrate - 1)
		worst = math.Max(worst, math.Max(e, s))
	}
	return worst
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
