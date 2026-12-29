// Command predprey lets hunters live on prey, with the equations of Lotka and
// Volterra. It is the simulation of F5, Chapter 9.
//
//	go run ./F5/predprey -out F5/predprey/out
//
// With x prey and y hunters:
//
//	dx/dt = a x - b x y      the prey grow, and hunters eat them
//	dy/dt = d x y - c y      the hunters grow on the prey, and die
//
// Both numbers go round for ever. Along each round one quantity stays the same:
//
//	V = d x - c ln x + b y - a ln y
//
// The program solves the equations with the rule of Runge and Kutta in lib/ode
// and does not use V. So the change of V shows the error of the method. The
// means of both numbers over one round are x = c/d and y = a/b, the level at
// rest, for each round, large or small.
//
// Fishing takes both species away at one rate e for each head. Then a becomes
// a - e and c becomes c + e. The mean of the prey goes up and that of the
// hunters goes down. This is the result of Volterra.
//
// The numbers are made up and belong to no species. Times are in years. There is
// no chance in the model, so there is no seed.
//
// It writes course.csv (both numbers and V in time), loops.csv (three rounds in
// the plane of the two numbers), drift.csv (the change of V for steps that are
// halved again and again), fishing.csv (the means against the rate of fishing)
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
		fmt.Fprintln(os.Stderr, "predprey:", err)
		os.Exit(1)
	}
}

// model holds the four rates.
type model struct {
	a float64 // growth of the prey, for each year
	b float64 // prey eaten, for each hunter, prey and year
	c float64 // death of the hunters, for each year
	d float64 // hunters gained, for each hunter, prey and year
}

const prey, hunters = 0, 1 // the places in a state

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("predprey", flag.ContinueOnError)
	fs.SetOutput(w)
	a := fs.Float64("a", 1, "the growth of the prey, for each year")
	b := fs.Float64("b", 0.02, "the prey eaten, for each hunter, prey and year")
	c := fs.Float64("c", 0.5, "the death of the hunters, for each year")
	d := fs.Float64("d", 0.001, "the hunters gained, for each hunter, prey and year")
	x := fs.Float64("prey", 1000, "the prey at the start")
	y := fs.Float64("hunters", 50, "the hunters at the start")
	fishing := fs.Float64("fishing", 0, "the rate at which both species are taken away, for each head and year")
	years := fs.Float64("years", 40, "the time to follow")
	step := fs.Float64("step", 0.02, "the step in time, in years")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	for _, v := range []float64{*a, *b, *c, *d, *x, *y, *years, *step} {
		if !(v >= 1e-9 && v <= 1e9) {
			return errors.New("the rates, the numbers, -years and -step must be from 1e-9 to 1e9")
		}
	}
	if !(*fishing >= 0 && *fishing < *a) {
		return errors.New("-fishing must be from 0 to less than -a: with more, the prey die out")
	}
	if *step > *years || *years / *step > 1e6 {
		return errors.New("-years must hold from 1 to 1,000,000 steps")
	}
	bare := model{*a, *b, *c, *d}
	m, start := bare.fished(*fishing), []float64{*x, *y}
	n := int(math.Floor(*years / *step * (1 + 1e-12)))
	course := m.solve(start, float64(n)**step, n)
	drift, err := m.drift(course)
	if err != nil {
		return err
	}
	r, err := m.round(start, *step)
	if err != nil {
		return err
	}
	if *out == "" {
		fmt.Fprintf(w, "one round takes %.4g years; mean prey %.4g, mean hunters %.4g (at rest %.4g and %.4g); prey from %.4g to %.4g, hunters from %.4g to %.4g; V drifts by at most %.2g\n",
			r.years, r.mean[prey], r.mean[hunters], m.c/m.d, m.a/m.b, r.least[prey], r.most[prey], r.least[hunters], r.most[hunters], drift)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./F5/predprey -a %g -b %g -c %g -d %g -prey %g -hunters %g -fishing %g -years %g -step %g -out F5/predprey/out\n", *a, *b, *c, *d, *x, *y, *fishing, *years, *step)
	rows := [][]string{{"years", "prey", "hunters", "v"}}
	each := max(1, n/500)
	for i := 0; i < len(course); i += each {
		p := course[i]
		rows = append(rows, []string{num(p.T), num(p.Y[prey]), num(p.Y[hunters]), strconv.FormatFloat(m.v(p.Y), 'g', 12, 64)})
	}
	loops, about := [][]string{{"loop", "years", "prey", "hunters"}}, []map[string]float64{}
	for i, times := range []float64{1.2, 2, 4} {
		one, err := m.round([]float64{times * m.c / m.d, m.a / m.b}, *step)
		if err != nil {
			return err
		}
		for j := 0; j < len(one.points); j += len(one.points) / 200 {
			p := one.points[j]
			loops = append(loops, []string{strconv.Itoa(i + 1), num(p.T), num(p.Y[prey]), num(p.Y[hunters])})
		}
		about = append(about, map[string]float64{"most_prey": round(one.most[prey]), "least_prey": round(one.least[prey]), "most_hunters": round(one.most[hunters]), "least_hunters": round(one.least[hunters]), "years": round(one.years), "mean_prey": round(one.mean[prey]), "mean_hunters": round(one.mean[hunters])})
	}
	table, before := [][]string{{"step_years", "largest_change_of_v", "falls_by"}}, 0.0
	for i := range 6 {
		steps := int(math.Ceil(*years/0.4)) << i
		change, err := m.drift(m.solve(start, *years, steps))
		if err != nil {
			return err
		}
		row := []string{num(*years / float64(steps)), num(change), ""}
		if i > 0 {
			row[2] = num(before / change)
		}
		table, before = append(table, row), change
	}
	fished := [][]string{{"fishing_rate", "mean_prey", "mean_hunters", "years_of_a_round"}}
	for i := range 6 {
		e := *a * float64(i) / 10
		one, err := bare.fished(e).round(start, *step)
		if err != nil {
			return err
		}
		fished = append(fished, []string{num(e), num(one.mean[prey]), num(one.mean[hunters]), num(one.years)})
	}
	for name, rows := range map[string][][]string{"course.csv": rows, "loops.csv": loops, "drift.csv": table, "fishing.csv": fished} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "step": *step, "years": *years,
		"prey_at_rest": round(m.c / m.d), "hunters_at_rest": round(m.a / m.b), "years_of_a_very_small_round": round(m.smallRound()),
		"years_of_a_round": round(r.years), "years_from_prey_peak_to_hunter_peak": round(r.lag), "mean_prey": round(r.mean[prey]), "mean_hunters": round(r.mean[hunters]),
		"most_prey": round(r.most[prey]), "least_prey": round(r.least[prey]), "most_hunters": round(r.most[hunters]), "least_hunters": round(r.least[hunters]),
		"v_at_the_start": round(m.v(start)), "largest_change_of_v": drift, "loops": about,
	})
}

// fished is the model with both species taken away at the rate e for each head.
func (m model) fished(e float64) model { return model{m.a - e, m.b, m.c + e, m.d} }

func (m model) change(_ float64, s []float64) []float64 {
	x, y := s[prey], s[hunters]
	return []float64{m.a*x - m.b*x*y, m.d*x*y - m.c*y}
}

// v is the quantity that stays the same along each solution.
func (m model) v(s []float64) float64 {
	x, y := s[prey], s[hunters]
	return m.d*x - m.c*math.Log(x) + m.b*y - m.a*math.Log(y)
}

func (m model) solve(start []float64, years float64, n int) []ode.Point {
	return ode.Solve(m.change, 0, start, years, n)
}

// smallRound is the time of a round close to the level at rest.
func (m model) smallRound() float64 { return 2 * math.Pi / math.Sqrt(m.a*m.c) }

// drift is the largest change of v from its value at the start.
func (m model) drift(points []ode.Point) (float64, error) {
	worst, first := 0.0, m.v(points[0].Y)
	for _, p := range points {
		worst = math.Max(worst, math.Abs(m.v(p.Y)-first))
	}
	if math.IsNaN(worst) || math.IsInf(worst, 0) {
		return 0, errTooLong
	}
	return worst, nil
}

var errTooLong = errors.New("a number is no longer above zero: take a shorter -step")

// loop is one round, from a peak of the prey to the next one.
type loop struct {
	points            []ode.Point // 2,001 points at equal distances in time
	years, lag        float64     // the time of the round, and from the prey peak to the hunter peak
	mean, least, most [2]float64
}

// round goes from a start to the next peak of the prey, and follows one round
// from there. The prey are at their peak when the hunters pass a/b on the way
// up.
func (m model) round(start []float64, h float64) (loop, error) {
	peak, _, err := m.nextPeak(start, h)
	if err != nil {
		return loop{}, err
	}
	_, years, err := m.nextPeak(peak, h)
	if err != nil {
		return loop{}, err
	}
	const n = 2000
	l := loop{points: m.solve(peak, years, n), years: years, least: [2]float64{math.Inf(1), math.Inf(1)}}
	for i, p := range l.points {
		for j, v := range p.Y {
			if v > l.most[j] && j == hunters {
				l.lag = p.T
			}
			l.least[j], l.most[j] = math.Min(l.least[j], v), math.Max(l.most[j], v)
			if i > 0 { // the first point and the last one are the same place
				l.mean[j] += v / n
			}
		}
	}
	return l, nil
}

// nextPeak follows the solution until the hunters have been above a/b, then
// below it, and pass it again on the way up. It gives the state and the time.
func (m model) nextPeak(s []float64, h float64) ([]float64, float64, error) {
	level, phase := m.a/m.b, 0
	for i := range 5000000 {
		next := ode.Step(m.change, 0, s, h)
		y := next[hunters]
		switch {
		case !(y > 0 && next[prey] > 0 && y < math.MaxFloat64):
			return nil, 0, errTooLong
		case phase == 0 && y > level*(1+1e-9):
			phase = 1
		case phase == 1 && y < level:
			phase = 2
		case phase == 2 && y >= level:
			// Find the moment inside this step by halving it.
			low, high := 0.0, h
			for range 60 {
				if middle := (low + high) / 2; ode.Step(m.change, 0, s, middle)[hunters] < level {
					low = middle
				} else {
					high = middle
				}
			}
			return ode.Step(m.change, 0, s, high), float64(i)*h + high, nil
		}
		s = next
	}
	return nil, 0, errors.New("no round in 5 million steps: the start is at rest, or the step is too short")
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
