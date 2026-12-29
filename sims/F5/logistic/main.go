// Command logistic follows a population that grows to a limit, and measures the
// error of the program that solves its equation. It is the simulation of F5,
// Chapter 4.
//
//	go run ./F5/logistic -out F5/logistic/out
//
// The population N changes at the rate
//
//	dN/dt = r N (1 - N/K)
//
// With few cells the growth is r for each cell. Near the limit K it stops. This
// equation has a closed solution, so the program can compare three things: the
// closed solution, the rule of Runge and Kutta in lib/ode, and straight steps,
// in which the rate at the start of a step holds for the whole step. A table
// that you fill by hand uses straight steps.
//
// The numbers are made up and belong to no species. Times are in hours. There is
// no chance in the model, so there is no seed.
//
// It writes curve.csv (the closed solution, and growth with no limit), steps.csv
// (both rules with the chosen step), errors.csv (the largest error for steps
// that are halved again and again) and summary.json. With no -out it prints one
// line.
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

	"github.com/tamnd/biology-handbook/sims/lib/kinetics"
	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "logistic:", err)
		os.Exit(1)
	}
}

// population holds the rate of growth for each hour, the limit and the number
// at the start.
type population struct{ r, k, start float64 }

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("logistic", flag.ContinueOnError)
	fs.SetOutput(w)
	r := fs.Float64("r", 0.5, "the rate of growth of each cell when there are few, for each hour")
	k := fs.Float64("k", 1000, "the limit, the carrying capacity")
	start := fs.Float64("start", 10, "the number at the start")
	hours := fs.Float64("hours", 24, "the time to follow")
	step := fs.Float64("step", 1, "the step in time, in hours")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	for _, x := range []float64{*r, *k, *start, *hours, *step} {
		if !(x >= 1e-6 && x <= 1e6) {
			return errors.New("-r, -k, -start, -hours and -step must be from 1e-6 to 1e6")
		}
	}
	if *step > *hours || *hours / *step > 1e6 {
		return errors.New("-hours must hold from 1 to 1,000,000 steps")
	}
	if *r**hours > 500 {
		return errors.New("-r times -hours must not be above 500: the population is at its limit long before")
	}
	p := population{*r, *k, *start}
	n := int(math.Floor(*hours / *step * (1 + 1e-12)))
	end := float64(n) * *step
	good, straight := p.solve(end, n), p.straight(end, n)
	worstGood, worstStraight := p.worst(good, 1), p.worst(straight, 1)
	if *out == "" {
		fmt.Fprintf(w, "after %g hours: closed solution %.6g, Runge and Kutta %.6g, straight steps %.6g; largest error on the way %.3g and %.3g; ", end, p.at(end), good[n].Y[0], straight[n].Y[0], worstGood, worstStraight)
		if p.start < p.k/2 {
			fmt.Fprintf(w, "half of the limit is reached after %.4g hours\n", p.half())
		} else {
			fmt.Fprintln(w, "the start is at or above half of the limit")
		}
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./F5/logistic -r %g -k %g -start %g -hours %g -step %g -out F5/logistic/out\n", p.r, p.k, p.start, *hours, *step)
	curve := [][]string{{"hours", "number", "rate", "number_with_no_limit"}}
	for i := range 241 {
		t := *hours * float64(i) / 240
		curve = append(curve, []string{num(t), num(p.at(t)), num(kinetics.Logistic(p.at(t), p.r, p.k)), num(p.start * math.Exp(p.r*t))})
	}
	steps := [][]string{{"hours", "closed_solution", "runge_kutta", "straight_steps"}}
	for i := range good {
		steps = append(steps, []string{num(good[i].T), num(p.at(good[i].T)), num(good[i].Y[0]), num(straight[i].Y[0])})
	}
	rows := p.errors(*hours, 8)
	table := [][]string{{"step_hours", "error_runge_kutta", "falls_by", "error_straight_steps", "falls_by_straight"}}
	for i, e := range rows {
		row := []string{num(e.step), num(e.good), "", num(e.straight), ""}
		if i > 0 {
			row[2], row[4] = num(rows[i-1].good/e.good), num(rows[i-1].straight/e.straight)
		}
		table = append(table, row)
	}
	for name, rows := range map[string][][]string{"curve.csv": curve, "steps.csv": steps, "errors.csv": table} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	summary := map[string]any{
		"simulated": true, "made_up_numbers": true, "r": p.r, "k": p.k, "start": p.start, "hours": *hours, "step": *step,
		"doubling_hours_when_small": round(math.Ln2 / p.r), "largest_rate": round(p.r * p.k / 4), "number_at_the_end": round(p.at(*hours)),
		"largest_error_runge_kutta": worstGood, "largest_error_straight_steps": worstStraight,
		"last_fall_runge_kutta": round(rows[len(rows)-2].good / rows[len(rows)-1].good), "last_fall_straight_steps": round(rows[len(rows)-2].straight / rows[len(rows)-1].straight),
	}
	if p.start < p.k/2 {
		summary["hours_to_half_of_the_limit"] = round(p.half())
	}
	return writeJSON(filepath.Join(*out, "summary.json"), summary)
}

// at is the closed solution.
func (p population) at(t float64) float64 { return kinetics.LogisticAt(t, p.start, p.r, p.k) }

// half is the time at which the closed solution passes k/2. There the
// population grows fastest.
func (p population) half() float64 { return math.Log((p.k-p.start)/p.start) / p.r }

func (p population) change(_ float64, y []float64) []float64 {
	return []float64{kinetics.Logistic(y[0], p.r, p.k)}
}

// solve takes n steps with the rule of Runge and Kutta.
func (p population) solve(hours float64, n int) []ode.Point {
	return ode.Solve(p.change, 0, []float64{p.start}, hours, n)
}

// straight takes n steps in which the rate at the start of the step holds for
// the whole step.
func (p population) straight(hours float64, n int) []ode.Point {
	h, y := hours/float64(n), p.start
	points := []ode.Point{{T: 0, Y: []float64{y}}}
	for i := range n {
		y += h * kinetics.Logistic(y, p.r, p.k)
		points = append(points, ode.Point{T: float64(i+1) * h, Y: []float64{y}})
	}
	return points
}

// worst is the largest distance from the closed solution, looking at each point
// whose number is a multiple of every.
func (p population) worst(points []ode.Point, every int) float64 {
	largest := 0.0
	for i := 0; i < len(points); i += every {
		largest = math.Max(largest, math.Abs(points[i].Y[0]-p.at(points[i].T)))
	}
	return largest
}

type stepError struct{ step, good, straight float64 }

// errors halves the step again and again. The first step is 1/r or a little
// shorter. All the errors are taken at the times of the longest step, so they
// can be compared.
func (p population) errors(hours float64, halvings int) []stepError {
	first := max(1, int(math.Ceil(p.r*hours)))
	var list []stepError
	for i := range halvings {
		every := 1 << i
		n := first * every
		list = append(list, stepError{hours / float64(n), p.worst(p.solve(hours, n), every), p.worst(p.straight(hours, n), every)})
	}
	return list
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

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
