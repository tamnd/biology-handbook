// Command foodchain follows energy from plants up a chain of eaters and keeps
// the books. It is the simulation of L1, Chapter 15.
//
//	go run ./L1/foodchain -out L1/foodchain/out
//
// Step 1 is the plants. Each day they build the same amount of energy into their
// bodies. Each step holds a standing stock of energy, and each day it loses one
// part in L of the stock, where L is the mean life of the energy in it, in days.
// Of what a step loses,
//
//	the share e is built into the bodies of the next step,
//	the share h is given off as heat by the next step, which uses it to live,
//	the rest is dead matter: bodies that nobody eats, and dung.
//
// All that the last step loses is dead matter. Decomposers use up the dead
// matter and give it off as heat. So the energy that the plants built is at each
// moment heat, dead matter or living stock, and nothing else. When the chain is
// at rest, step n builds e^(n-1) of what the plants build.
//
// The numbers are made up. Energies are in kilojoules for one square metre, and
// a year has 365 days. There is no chance in the model, so there is no seed.
//
// It writes steps.csv (what each step builds and holds in the last year),
// books.csv (where the energy is after each year), days.csv (the first days, one
// by one), efficiency.csv (five steps with other efficiencies) and summary.json.
// With no -out it prints one line for each step and one for the books.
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
	"slices"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "foodchain:", err)
		os.Exit(1)
	}
}

const (
	year     = 365 // the days of a year
	listDays = 10  // the days in days.csv
)

// chain holds the numbers of a food chain. The step i passes the share pass[i]
// of what it loses to the step i + 1.
type chain struct {
	made float64   // the energy that the plants build each day
	pass []float64 // one number less than there are steps
	heat float64   // the share that the eater gives off as heat
	life []float64 // the mean life of the energy in each step, in days
	dead float64   // the mean life of the energy in dead matter, in days
}

// state holds the stocks, and all that has passed since the start.
type state struct {
	stock       []float64 // the living stock of each step
	dead        float64   // the energy in dead matter
	built       []float64 // what each step has built
	heatEaters  float64
	heatDecayed float64
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("foodchain", flag.ContinueOnError)
	fs.SetOutput(w)
	made := fs.Float64("made", 20000, "the energy that the plants build into their bodies in a year, in kJ on one square metre")
	pass := fs.String("efficiency", "0.1", "the share that one step builds of what the step below loses: one number, or one for each step above the plants, with commas")
	heat := fs.Float64("heat", 0.3, "the share of what a step loses that the next step gives off as heat")
	life := fs.String("life", "365,365,1095,3650", "the mean life of the energy in each step, in days, with commas; it sets the number of steps")
	dead := fs.Float64("dead", 1095, "the mean life of the energy in dead matter, in days")
	years := fs.Int("years", 100, "the time to follow")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a table")
	if err := fs.Parse(args); err != nil {
		return err
	}
	c := chain{made: *made / year, heat: *heat, dead: *dead}
	var err error
	if c.life, err = numbers(*life); err != nil || len(c.life) > 20 {
		return errors.New("-life must be 1 to 20 numbers with commas between them")
	}
	if c.pass, err = numbers(*pass); err != nil {
		return errors.New("-efficiency must be numbers with commas between them")
	}
	if len(c.pass) == 1 {
		c.pass = slices.Repeat(c.pass, len(c.life)-1)
	}
	if len(c.pass) != len(c.life)-1 {
		return errors.New("-efficiency must be one number, or one for each step above the plants")
	}
	if !(*made > 0 && *made <= 1e9) || !(c.heat >= 0 && c.heat <= 1) || *years < 1 || *years > 10000 {
		return errors.New("-made must be above 0, -heat from 0 to 1 and -years from 1 to 10,000")
	}
	for _, e := range c.pass {
		if !(e >= 0 && e+c.heat <= 1) {
			return errors.New("an efficiency must be at least 0, and with -heat not above 1")
		}
	}
	for _, x := range append([]float64{c.dead}, c.life...) {
		if !(x >= 1 && x <= 1e6) {
			return errors.New("each mean life must be from 1 to 1,000,000 days")
		}
	}

	history := []state{c.empty()}
	for range *years {
		s := history[len(history)-1].copy()
		for range year {
			c.day(&s)
		}
		history = append(history, s)
	}
	end, before := history[*years], history[*years-1]
	share := c.shares()
	if *out == "" {
		for i := range c.life {
			built := end.built[i] - before.built[i]
			fmt.Fprintf(w, "step %d: builds %.5g kJ in the last year, %.4g percent of the plants (at rest %.4g percent); holds %.5g kJ\n", i+1, built, 100*built / *made, 100*share[i], end.stock[i])
		}
		total := *made * float64(*years)
		fmt.Fprintf(w, "of %.6g kJ in %d years: heat of eaters %.6g, heat of decomposers %.6g, dead matter %.6g, living %.6g; not accounted for %.1g\n", total, *years, end.heatEaters, end.heatDecayed, end.dead, sum(end.stock), total-end.total())
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# computed from made-up numbers: go run ./L1/foodchain -made %g -efficiency %s -heat %g -life %s -dead %g -years %d -out L1/foodchain/out\n", *made, *pass, *heat, *life, *dead, *years)
	steps := [][]string{{"step", "built_kj_in_the_last_year", "built_at_rest", "share_of_the_plants_at_rest", "stock_kj", "stock_at_rest", "mean_life_days"}}
	var list []map[string]any
	for i := range c.life {
		built := end.built[i] - before.built[i]
		steps = append(steps, []string{strconv.Itoa(i + 1), num(built), num(*made * share[i]), num(share[i]), num(end.stock[i]), num(c.made * share[i] * c.life[i]), num(c.life[i])})
		list = append(list, map[string]any{"step": i + 1, "built_in_the_last_year": round(built), "built_at_rest": round(*made * share[i]), "stock": round(end.stock[i])})
	}
	books := [][]string{{"years", "built_by_plants", "heat_of_eaters", "heat_of_decomposers", "dead_matter", "living_stock"}}
	for i, s := range history {
		books = append(books, []string{strconv.Itoa(i), num(s.built[0]), num(s.heatEaters), num(s.heatDecayed), num(s.dead), num(sum(s.stock))})
	}
	days := [][]string{{"day", "built_by_plants", "heat_of_eaters", "heat_of_decomposers", "dead_matter"}}
	for i := range c.life {
		days[0] = append(days[0], fmt.Sprintf("stock_%d", i+1))
	}
	s := c.empty()
	for d := range listDays {
		c.day(&s)
		row := []string{strconv.Itoa(d + 1), num(s.built[0]), num(s.heatEaters), num(s.heatDecayed), num(s.dead)}
		for _, x := range s.stock {
			row = append(row, num(x))
		}
		days = append(days, row)
	}
	table := [][]string{{"efficiency", "step_1", "step_2", "step_3", "step_4", "step_5"}}
	for _, e := range []float64{0.05, 0.1, 0.15, 0.2, 0.3} {
		row := []string{num(e)}
		for n := range 5 {
			row = append(row, num(*made*math.Pow(e, float64(n))))
		}
		table = append(table, row)
	}
	for name, rows := range map[string][][]string{"steps.csv": steps, "books.csv": books, "days.csv": days, "efficiency.csv": table} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "made_in_a_year": *made, "efficiency": c.pass, "heat": c.heat, "life_days": c.life, "dead_life_days": c.dead, "years": *years, "steps": list,
		"built_by_plants_in_all": round(end.built[0]), "heat_of_eaters": round(end.heatEaters), "heat_of_decomposers": round(end.heatDecayed), "dead_matter": round(end.dead), "living_stock": round(sum(end.stock)),
		"not_accounted_for": round(end.built[0] - end.total()),
	})
}

// empty is the start: bare ground.
func (c chain) empty() state {
	return state{stock: make([]float64, len(c.life)), built: make([]float64, len(c.life))}
}

// day moves the energy of one day. All steps lose their share of the stock that
// they have in the morning, and then the energy arrives where it goes.
func (c chain) day(s *state) {
	decayed := s.dead / c.dead
	s.dead -= decayed
	s.heatDecayed += decayed
	arrives := c.made
	for i := range c.life {
		loses := s.stock[i] / c.life[i]
		s.stock[i] += arrives - loses
		s.built[i] += arrives
		if i == len(c.life)-1 {
			s.dead += loses
			break
		}
		arrives = c.pass[i] * loses
		warm := c.heat * loses
		s.heatEaters += warm
		s.dead += loses - arrives - warm
	}
}

// shares gives what each step builds at rest, as a share of what the plants
// build: the product of the efficiencies up to that step.
func (c chain) shares() []float64 {
	list := []float64{1}
	for i, e := range c.pass {
		list = append(list, list[i]*e)
	}
	return list
}

func (s state) copy() state {
	s.stock = append([]float64(nil), s.stock...)
	s.built = append([]float64(nil), s.built...)
	return s
}

// total is all the energy in the books: heat, dead matter and living stock.
func (s state) total() float64 { return s.heatEaters + s.heatDecayed + s.dead + sum(s.stock) }

func sum(list []float64) float64 {
	total := 0.0
	for _, x := range list {
		total += x
	}
	return total
}

func numbers(text string) ([]float64, error) {
	var list []float64
	for _, part := range strings.Split(text, ",") {
		x, err := strconv.ParseFloat(strings.TrimSpace(part), 64)
		if err != nil {
			return nil, err
		}
		list = append(list, x)
	}
	return list, nil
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
