// Command growth follows a culture of bacteria that double and use up one
// food. It is the simulation of B1, Chapter 6.
//
//	go run ./B1/growth -out B1/growth/out
//
// A flask holds a harmless laboratory strain, E. coli K-12, and glucose. First
// the cells wait (the lag). Then they double, and each new cell uses up its
// share of the glucose. The speed of growth depends on the glucose that is
// left, by the relation of Monod: full speed when there is much of it, half
// speed at one low concentration, and no growth at zero.
//
// The program draws the straight line through the natural logarithm of the
// number of cells in the exponential part. Its slope should be ln 2 divided by
// the doubling time.
//
// It writes table.csv, result.txt and summary.json. With no -out it prints the
// result as text. Nothing in it is random.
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

const (
	stepsInAMinute = 60 // the model goes forward second by second
	every          = 10 // the minutes from one reading to the next
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "growth:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("growth", flag.ContinueOnError)
	fs.SetOutput(w)
	var c culture
	fs.Float64Var(&c.double, "double", 60, "the doubling time in minutes when there is plenty of glucose")
	fs.IntVar(&c.lag, "lag", 60, "the minutes before the cells begin to grow")
	fs.Float64Var(&c.start, "start", 1e6, "the cells in a millilitre at the start")
	fs.Float64Var(&c.sugar, "sugar", 1000, "the glucose at the start, in micromoles in a litre")
	fs.Float64Var(&c.half, "half", 5, "the glucose at which the cells grow at half speed, in micromoles in a litre")
	fs.Float64Var(&c.feeds, "feeds", 250000, "the new cells in a millilitre that each micromole of glucose in a litre feeds")
	hours := fs.Int("hours", 12, "the number of hours to follow")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if err := c.check(*hours); err != nil {
		return err
	}

	day := c.grow(60**hours, stepsInAMinute)
	readings := c.read(day)
	r := c.result(day, readings)
	text := c.text(*hours, readings, r)
	if *out == "" {
		_, err := io.WriteString(w, text)
		return err
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./B1/growth -double %g -lag %d -start %.0f -sugar %g -half %g -feeds %.0f -hours %d -out B1/growth/out\n",
		c.double, c.lag, c.start, c.sugar, c.half, c.feeds, *hours)
	if err := writeCSV(filepath.Join(*out, "table.csv"), command, table(readings)); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "doubling_minutes": c.double, "lag_minutes": c.lag, "start_cells_per_ml": c.start,
		"glucose_umol_per_l": c.sugar, "half_speed_umol_per_l": c.half, "cells_per_ml_per_umol_per_l": c.feeds, "hours": *hours,
		"readings_in_the_line": r.points, "slope_per_minute": round(r.slope), "ln2_over_doubling_time": round(math.Ln2 / c.double),
		"doubling_minutes_from_the_line": round(r.double), "half_eaten_minute": r.halfEaten, "one_percent_left_minute": r.nearlyGone,
		"cells_per_ml_at_the_end": round(day[len(day)-1].cells),
	})
}

// culture is what a person chooses before the start.
type culture struct {
	double float64 // the doubling time with plenty of food, in minutes
	lag    int     // in minutes
	start  float64 // cells in a millilitre
	sugar  float64 // micromoles in a litre
	half   float64 // the sugar for half speed, micromoles in a litre
	feeds  float64 // the new cells in a millilitre for each micromole in a litre
}

func (c culture) check(hours int) error {
	switch {
	case !(c.double >= 10 && c.double <= 10000):
		return errors.New("-double must be from 10 to 10000 minutes")
	case hours < 1 || hours > 240:
		return errors.New("-hours must be from 1 to 240")
	case c.lag < 0 || c.lag > 60*hours:
		return errors.New("-lag must be from 0 minutes to the end of the run")
	case !(c.start >= 1 && c.start <= 1e12):
		return errors.New("-start must be from 1 to 1000000000000")
	case !(c.sugar > 0 && c.sugar <= 1e6):
		return errors.New("-sugar must be above 0 and at most 1000000")
	case !(c.half > 0 && c.half <= 1e6):
		return errors.New("-half must be above 0 and at most 1000000")
	case !(c.feeds >= 1 && c.feeds <= 1e9):
		return errors.New("-feeds must be from 1 to 1000000000")
	}
	return nil
}

// flask is what is in the flask at one moment.
type flask struct{ cells, sugar float64 }

// speed is the growth rate as a share of full speed, by the relation of Monod.
func (c culture) speed(sugar float64) float64 { return sugar / (c.half + sugar) }

// step goes forward by a part of a minute. At full speed the cells double in
// one doubling time. No more cells are born than the sugar feeds.
func (c culture) step(now flask, minutes float64) flask {
	doublings := c.speed(now.sugar) * minutes / c.double
	born := min(now.cells*(math.Exp2(doublings)-1), now.sugar*c.feeds)
	return flask{now.cells + born, max(0, now.sugar-born/c.feeds)}
}

// grow gives the flask at each full minute.
func (c culture) grow(minutes, steps int) []flask {
	now := flask{c.start, c.sugar}
	day := []flask{now}
	for minute := range minutes {
		if minute >= c.lag {
			for range steps {
				now = c.step(now, 1/float64(steps))
			}
		}
		day = append(day, now)
	}
	return day
}

// part names the part of the growth curve. The exponential part lasts as long
// as the speed is at least 98 percent of the speed at the start. The cells
// count as stationary when it is below 1 percent of that.
func (c culture) part(minute int, sugar float64) string {
	share := c.speed(sugar) / c.speed(c.sugar)
	switch {
	case minute < c.lag:
		return "lag"
	case share >= 0.98:
		return "exponential"
	case share >= 0.01:
		return "slowing down"
	}
	return "stationary"
}

// reading is what a person notes who looks at the flask every 10 minutes.
type reading struct {
	minute int
	flask
	part string
}

func (c culture) read(day []flask) []reading {
	var rs []reading
	for minute := 0; minute < len(day); minute += every {
		rs = append(rs, reading{minute, day[minute], c.part(minute, day[minute].sugar)})
	}
	return rs
}

type result struct {
	points                int     // the readings in the exponential part
	slope, double         float64 // for each minute, and the doubling time that it gives
	from, to              int     // the first and the last of these readings
	halfEaten, nearlyGone int     // the minute when half, or 99 percent, of the sugar is gone; -1 for never
}

func (c culture) result(day []flask, readings []reading) result {
	r := result{halfEaten: firstBelow(day, c.sugar/2), nearlyGone: firstBelow(day, c.sugar/100)}
	var minutes, logs []float64
	for _, x := range readings {
		if x.part != "exponential" {
			continue
		}
		if r.points == 0 {
			r.from = x.minute
		}
		r.to = x.minute
		r.points++
		minutes = append(minutes, float64(x.minute))
		logs = append(logs, math.Log(x.cells))
	}
	if r.points >= 3 {
		r.slope = slope(minutes, logs)
		r.double = math.Ln2 / r.slope
	}
	return r
}

// firstBelow is the first minute with no more sugar than the limit, or -1.
func firstBelow(day []flask, limit float64) int {
	for minute, f := range day {
		if f.sugar <= limit {
			return minute
		}
	}
	return -1
}

// slope is the slope of the straight line that lies closest to the points, by
// least squares.
func slope(xs, ys []float64) float64 {
	n := float64(len(xs))
	var mx, my, up, down float64
	for i := range xs {
		mx += xs[i] / n
		my += ys[i] / n
	}
	for i := range xs {
		up += (xs[i] - mx) * (ys[i] - my)
		down += (xs[i] - mx) * (xs[i] - mx)
	}
	return up / down
}

func (c culture) text(hours int, readings []reading, r result) string {
	var t strings.Builder
	fmt.Fprintf(&t, "A flask with E. coli K-12, simulated.\n")
	fmt.Fprintf(&t, "At the start: %s cells in 1 mL and %s micromoles of glucose in 1 L.\n", whole(c.start), num(c.sugar))
	fmt.Fprintf(&t, "Doubling time with plenty of glucose: %s minutes. Lag: %d minutes.\n\n", num(c.double), c.lag)
	fmt.Fprintf(&t, "    hour     cells in 1 mL    ln of cells    glucose left    part\n")
	for _, x := range readings {
		if x.minute%60 == 0 {
			fmt.Fprintf(&t, "%8d  %15s  %13.2f  %7.1f of 100    %s\n", x.minute/60, whole(x.cells), math.Log(x.cells), 100*x.sugar/c.sugar, x.part)
		}
	}
	if r.points < 3 {
		fmt.Fprintf(&t, "\nThere are fewer than 3 readings in the exponential part, too few for a line.\n")
	} else {
		fmt.Fprintf(&t, "\nThe exponential part: %d readings, from minute %d to minute %d.\n", r.points, r.from, r.to)
		fmt.Fprintf(&t, "Slope of the line through the natural logarithms:   %.5f for each minute\n", r.slope)
		fmt.Fprintf(&t, "ln 2 divided by the doubling time of %s minutes:    %.5f for each minute\n", num(c.double), math.Ln2/c.double)
		fmt.Fprintf(&t, "Doubling time that the line gives:                  %.1f minutes\n", r.double)
	}
	switch {
	case r.halfEaten < 0:
		fmt.Fprintf(&t, "\nAfter %d hours less than half of the glucose is gone.\n", hours)
	case r.nearlyGone < 0:
		fmt.Fprintf(&t, "\nHalf of the glucose is gone after %d minutes.\n", r.halfEaten)
	default:
		fmt.Fprintf(&t, "\nHalf of the glucose is gone after %d minutes, and 99 of 100 parts after %d minutes.\n", r.halfEaten, r.nearlyGone)
		fmt.Fprintf(&t, "So the first half lasted %d minutes from the end of the lag, and nearly all the rest %d.\n", r.halfEaten-c.lag, r.nearlyGone-r.halfEaten)
	}
	return t.String()
}

func table(readings []reading) [][]string {
	rows := [][]string{{"minutes", "cells_per_ml", "ln_cells", "glucose_umol_per_l", "part"}}
	for _, x := range readings {
		rows = append(rows, []string{strconv.Itoa(x.minute), num(x.cells), num(math.Log(x.cells)), num(x.sugar), x.part})
	}
	return rows
}

// whole writes a number with no decimals and with commas.
func whole(x float64) string {
	s := strconv.FormatFloat(math.Round(x), 'f', 0, 64)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
}

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

// round keeps six decimals for summary.json.
func round(x float64) float64 { return math.Round(x*1e6) / 1e6 }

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
