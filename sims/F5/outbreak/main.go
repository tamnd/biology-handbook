// Command outbreak follows a common infection through a town, with the textbook
// model of susceptible, infected and recovered people. It is the simulation of
// F5, Chapter 10.
//
//	go run ./F5/outbreak -out F5/outbreak/out
//
// With S susceptible, I infected and R recovered people, N in all:
//
//	dS/dt = -beta S I/N
//	dI/dt = beta S I/N - gamma I
//	dR/dt = gamma I
//
// The number R0 = beta/gamma is the mean number of people whom one infected
// person infects when nearly all others are susceptible. When R0 is above 1 and
// few people are infected at the start, the final share z of people who have
// been infected obeys
//
//	z = 1 - exp(-R0 z)
//
// The program solves the three equations with the rule of Runge and Kutta in
// lib/ode, follows them until the outbreak is over, and does not use the
// equation for z. It compares the two.
//
// The numbers are made up and belong to no disease. Times are in days. There is
// no chance in the model, so there is no seed.
//
// It writes course.csv (the three groups in time), final.csv (the final share
// and the peak against R0), immune.csv (the same against the share of people who
// are immune from the start) and summary.json. With no -out it prints one line.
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
		fmt.Fprintln(os.Stderr, "outbreak:", err)
		os.Exit(1)
	}
}

// town holds the two rates, for each day, and the start as shares of all
// people. The immune people count as recovered.
type town struct{ beta, gamma, infected, immune float64 }

// The places of the three shares in a state.
const (
	susceptible = iota
	infected
	recovered
)

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("outbreak", flag.ContinueOnError)
	fs.SetOutput(w)
	beta := fs.Float64("beta", 0.5, "the rate of infection, for each day")
	gamma := fs.Float64("gamma", 0.25, "the rate of recovery, for each day; the mean time of an infection is 1/gamma")
	people := fs.Float64("people", 10000, "all the people of the town")
	first := fs.Float64("infected", 1, "the people who are infected at the start")
	immune := fs.Float64("immune", 0, "the share of people who are immune from the start, from 0 to 0.99")
	days := fs.Float64("days", 120, "the time that course.csv shows")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	for _, x := range []float64{*beta, *gamma} {
		if !(x >= 1e-3 && x <= 100) {
			return errors.New("-beta and -gamma must be from 0.001 to 100")
		}
	}
	if !(*people >= 1 && *people <= 1e10) || !(*immune >= 0 && *immune <= 0.99) || !(*first / *people >= 1e-8 && *first / *people <= 0.99*(1-*immune)) {
		return errors.New("-people must be from 1 to 1e10, -immune from 0 to 0.99, and -infected from 1e-8 of the people to less than all who are not immune")
	}
	if !(*days >= 1 && *days*(*beta+*gamma) <= 1e5) {
		return errors.New("-days must be from 1 to 100,000 divided by the sum of the rates")
	}
	c := town{*beta, *gamma, *first / *people, *immune}
	end, err := c.outcome()
	if err != nil {
		return err
	}
	n, exact := *people, c.finalFromStart()
	if *out == "" {
		fmt.Fprintf(w, "R0 = %.4g: %.4g%% of the people are infected in the end (exact for this start %.4g%%, by z = 1 - exp(-R0 z) %.4g%%); the peak is on day %.4g with %.4g people infected at once\n",
			c.r0(), 100*end.infected, 100*exact, 100*finalShare(c.r0()*(1-c.immune))*(1-c.immune), end.peakDay, n*end.peak)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./F5/outbreak -beta %g -gamma %g -people %g -infected %g -immune %g -days %g -out F5/outbreak/out\n", *beta, *gamma, *people, *first, *immune, *days)
	course := [][]string{{"days", "susceptible", "infected", "recovered", "new_infections_each_day"}}
	const points = 240
	each := max(1, int(math.Ceil(*days/points/c.step())))
	all := ode.Solve(c.change, 0, c.start(), *days, points*each)
	for i := 0; i < len(all); i += each {
		s := all[i].Y
		course = append(course, []string{num(all[i].T), num(n * s[susceptible]), num(n * s[infected]), num(n * s[recovered]), num(n * c.beta * s[susceptible] * s[infected])})
	}
	final := [][]string{{"r0", "final_share_by_formula", "final_share_of_the_run", "largest_share_infected_at_once", "peak_day", "share_susceptible_at_the_peak"}}
	for _, r0 := range []float64{0.5, 0.8, 0.9, 1, 1.1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4, 5} {
		one := c
		one.beta, one.immune = r0*c.gamma, 0
		e, err := one.outcome()
		if err != nil {
			return err
		}
		final = append(final, []string{num(r0), num(finalShare(r0)), num(e.infected), num(e.peak), num(e.peakDay), num(e.susceptibleAtPeak)})
	}
	shares := [][]string{{"immune_share", "final_share_by_formula", "final_share_of_the_run", "largest_share_infected_at_once"}}
	for i := range 15 {
		one := c
		one.immune = float64(i) / 20
		e, err := one.outcome()
		if err != nil {
			return err
		}
		shares = append(shares, []string{num(one.immune), num((1 - one.immune) * finalShare(c.r0()*(1-one.immune))), num(e.infected), num(e.peak)})
	}
	for name, rows := range map[string][][]string{"course.csv": course, "final.csv": final, "immune.csv": shares} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "people": n, "r0": round(c.r0()), "mean_days_infected": round(1 / c.gamma),
		"final_share": round(end.infected), "final_share_exact_for_this_start": round(exact), "final_share_by_formula": round((1 - c.immune) * finalShare(c.r0()*(1-c.immune))),
		"people_never_infected": math.Round(n * (1 - c.immune - end.infected)), "peak_day": round(end.peakDay), "infected_at_the_peak": math.Round(n * end.peak),
		"susceptible_at_the_peak": math.Round(n * end.susceptibleAtPeak), "infected_after_the_peak": math.Round(n * (end.susceptibleAtPeak - (1 - c.immune - end.infected))),
		"immune_share_at_the_threshold": round(math.Max(0, 1-1/c.r0())),
	})
}

func (c town) r0() float64 { return c.beta / c.gamma }

func (c town) start() []float64 {
	return []float64{1 - c.immune - c.infected, c.infected, c.immune}
}

func (c town) change(_ float64, s []float64) []float64 {
	caught, well := c.beta*s[susceptible]*s[infected], c.gamma*s[infected]
	return []float64{-caught, caught - well, well}
}

// step is short beside the times 1/beta and 1/gamma.
func (c town) step() float64 { return 0.05 / (c.beta + c.gamma) }

// outcome of an outbreak, in shares of all people.
type outcome struct {
	infected                float64 // ever infected, with the first ones
	peak, susceptibleAtPeak float64
	peakDay                 float64
}

// outcome follows the town until the infected are fewer than a millionth of
// those at the start and less than 1e-10 of all people.
func (c town) outcome() (outcome, error) {
	s, h, o := c.start(), c.step(), outcome{}
	for i := range 20000000 {
		if s[infected] > o.peak {
			o.peak, o.susceptibleAtPeak, o.peakDay = s[infected], s[susceptible], float64(i)*h
		}
		if s[infected] < math.Min(1e-10, 1e-6*c.infected) {
			o.infected = 1 - c.immune - s[susceptible]
			return o, nil
		}
		s = ode.Step(c.change, 0, s, h)
	}
	return o, errors.New("the outbreak is not over after 20 million steps: take more people at the start, or an R0 further from 1")
}

// finalShare is the largest solution of z = 1 - exp(-R0 z) from 0 to 1. It is 0
// when R0 is 1 or less. When R0 is above 1, the right side less the left side is
// largest at z = ln(R0)/R0, where it is above zero, and it is below zero at
// z = 1. So the solution lies between these two.
func finalShare(r0 float64) float64 {
	if r0 <= 1 {
		return 0
	}
	low, high := math.Log(r0)/r0, 1.0
	for range 100 {
		if z := (low + high) / 2; -math.Expm1(-r0*z) > z {
			low = z
		} else {
			high = z
		}
	}
	return (low + high) / 2
}

// finalFromStart is the exact final share for this start. The rates give
// dS/dR = -R0 S, so at the end s = s0 exp(-R0 (s0 + i0 - s)) for the share s that
// was never infected. One solution lies between 0 and s0.
func (c town) finalFromStart() float64 {
	s0 := 1 - c.immune - c.infected
	low, high := 0.0, s0
	for range 200 {
		if s := (low + high) / 2; s < s0*math.Exp(-c.r0()*(s0+c.infected-s)) {
			low = s
		} else {
			high = s
		}
	}
	return s0 + c.infected - (low+high)/2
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
