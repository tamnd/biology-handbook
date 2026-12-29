// Command setpoint follows a body that is kept near its temperature at rest by
// an answer in proportion to the error. It is the simulation of A2, Chapter 2.
//
//	go run ./A2/setpoint -out A2/setpoint/out
//
// The distance x from rest, in °C, changes at the rate
//
//	dx/dt = load - leak x - gain x
//
// The load is steady: hard work warms the body, and cold air cools it. The leak
// is the heat that flows out without any order from the body. The gain is the
// answer of the body, such as sweat or shivering, for each °C of distance.
//
// The program solves this equation with the package lib/ode. It puts the load
// on, waits until x stays the same and reads the distance that remains. Then it
// takes the load away and measures the way back.
//
// The numbers are made up and belong to no person. There is no chance in the
// model, so there is no seed. This is a teaching model, no medical instrument,
// and it gives no advice.
//
// It writes course.csv (the temperature in time, with and without an answer),
// gains.csv (the distance that remains and the way back, for six gains),
// result.txt (the text that it prints) and summary.json. With no -out it only
// prints the text.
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

	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "setpoint:", err)
		os.Exit(1)
	}
}

// loop holds the load in °C for each hour, and the leak and the gain in °C for
// each hour and each °C of distance from rest.
type loop struct{ load, leak, gain float64 }

// gains are the answers in the table.
var gains = []float64{0, 0.5, 1.5, 3.5, 7.5, 15.5}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("setpoint", flag.ContinueOnError)
	fs.SetOutput(w)
	rest := fs.Float64("rest", 37, "the temperature at rest, in °C")
	load := fs.Float64("load", 2, "the steady load in °C for each hour; below zero it cools")
	leak := fs.Float64("leak", 0.5, "the leak in °C for each hour and each °C from rest")
	gain := fs.Float64("gain", 3.5, "the answer of the body in °C for each hour and each °C from rest")
	on := fs.Float64("on", 6, "the hours with the load")
	off := fs.Float64("off", 6, "the hours after the load")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*rest >= -100 && *rest <= 100 && *load >= -100 && *load <= 100) {
		return errors.New("-rest and -load must be from -100 to 100")
	}
	if !(*leak >= 0.001 && *leak <= 1000 && *gain >= 0 && *gain <= 1000) {
		return errors.New("-leak must be from 0.001 to 1000, and -gain from 0 to 1000")
	}
	if !(*on > 0 && *on <= 100 && *off > 0 && *off <= 100) {
		return errors.New("-on and -off must be above 0 and at most 100 hours")
	}
	l := loop{*load, *leak, *gain}
	text := l.report(*rest)
	fmt.Fprint(w, text)
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./A2/setpoint -rest %g -load %g -leak %g -gain %g -on %g -off %g -out A2/setpoint/out\n",
		*rest, l.load, l.leak, l.gain, *on, *off)
	free := loop{l.load, l.leak, 0}
	with, without := l.follow(*on, *off, 120), free.follow(*on, *off, 120)
	course := [][]string{{"hours", "load", "temperature", "temperature_with_no_answer"}}
	for i, p := range with {
		now := l.load
		if i > 120 {
			now = 0
		}
		course = append(course, []string{num(p.T), num(now), num(*rest + p.Y[0]), num(*rest + without[i].Y[0])})
	}
	table := [][]string{{"gain", "distance_that_remains", "load_over_leak_and_gain", "minutes_to_half_of_the_way_back"}}
	for _, g := range gains {
		one := loop{l.load, l.leak, g}
		table = append(table, []string{num(g), num(one.remains()), num(one.rule()), num(60 * one.half())})
	}
	for name, rows := range map[string][][]string{"course.csv": course, "gains.csv": table} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "rest": *rest, "load": l.load, "leak": l.leak, "gain": l.gain,
		"distance_that_remains": round(l.remains()), "distance_with_no_answer": round(free.remains()),
		"minutes_to_half_of_the_way_back": round(60 * l.half()), "minutes_with_no_answer": round(60 * free.half()),
		"temperature_when_the_load_ends": round(*rest + with[120].Y[0]), "temperature_then_with_no_answer": round(*rest + without[120].Y[0]),
	})
}

// change is the rate of change of the distance from rest.
func (l loop) change(_ float64, x []float64) []float64 {
	return []float64{l.load - l.leak*x[0] - l.gain*x[0]}
}

// step is a time that is short beside the time in which the loop answers.
func (l loop) step() float64 { return 0.02 / (l.leak + l.gain) }

// solve goes on for a time from the distance x and gives n+1 points.
func (l loop) solve(x, hours float64, n int) []ode.Point {
	each := int(math.Ceil(hours / float64(n) / l.step()))
	all := ode.Solve(l.change, 0, []float64{x}, hours, n*each)
	var points []ode.Point
	for i := 0; i <= n; i++ {
		points = append(points, all[i*each])
	}
	return points
}

// follow starts at rest, holds the load for some hours and takes it away. Each
// of the two parts has n steps in the output.
func (l loop) follow(on, off float64, n int) []ode.Point {
	points := l.solve(0, on, n)
	l.load = 0
	for _, p := range l.solve(points[n].Y[0], off, n)[1:] {
		points = append(points, ode.Point{T: on + p.T, Y: p.Y})
	}
	return points
}

// remains holds the load until the distance no longer changes, and reads it. It
// does not use the rule below.
func (l loop) remains() float64 {
	x, h := []float64{0}, l.step()
	for {
		next := ode.Step(l.change, 0, x, h)
		if math.Abs(next[0]-x[0]) <= 1e-13*math.Abs(next[0]) {
			return next[0]
		}
		x = next
	}
}

// rule is the result of the text: the load divided by the leak and the gain
// together.
func (l loop) rule() float64 { return l.load / (l.leak + l.gain) }

// half starts at a distance of 1 with no load and gives the hours until half of
// it is gone. Inside the last step the fall has the same share for each time.
func (l loop) half() float64 {
	l.load = 0
	x, h, t := []float64{1}, l.step(), 0.0
	for {
		next := ode.Step(l.change, 0, x, h)
		if next[0] <= 0.5 {
			return t + h*math.Log(x[0]/0.5)/math.Log(x[0]/next[0])
		}
		x, t = next, t+h
	}
}

// report is the text for the reader.
func (l loop) report(rest float64) string {
	var b strings.Builder
	verb := "warms"
	if l.load < 0 {
		verb = "cools"
	}
	fmt.Fprintf(&b, "A made-up body rests at %g °C. A steady load %s it by %g °C each hour.\n", rest, verb, math.Abs(l.load))
	fmt.Fprintf(&b, "For each °C away from rest, a leak takes back %g °C each hour.\n", l.leak)
	fmt.Fprintf(&b, "The body answers too: the gain says how much more it takes back.\n\n")
	fmt.Fprintf(&b, "   gain   distance that remains   temperature   half of the way back\n")
	line := func(mark string, one loop) {
		x := one.remains()
		fmt.Fprintf(&b, "%s%6g%18.3f °C%14.3f °C%15.1f minutes\n", mark, one.gain, x, rest+x, 60*one.half())
	}
	for _, g := range gains {
		if g != l.gain {
			line(" ", loop{l.load, l.leak, g})
		} else {
			line("*", l)
		}
	}
	if !has(gains, l.gain) {
		line("*", l)
	}
	fmt.Fprintf(&b, "\n* The gain that you chose. Check: %g / (%g + %g) = %.3f °C.\n", l.load, l.leak, l.gain, l.rule())
	if l.load != 0 {
		fmt.Fprintf(&b, "More gain leaves a smaller distance, and none of them leaves zero.\n")
	}
	fmt.Fprintf(&b, "This is a teaching model with made-up numbers. It gives no medical advice.\n")
	return b.String()
}

func has(list []float64, x float64) bool {
	for _, y := range list {
		if x == y {
			return true
		}
	}
	return false
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

// writeCSV puts the comment first, so that nobody takes the numbers for
// measured ones.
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

func writeJSON(path string, v any) error {
	data, err := json.MarshalIndent(v, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, append(data, '\n'), 0o644)
}
