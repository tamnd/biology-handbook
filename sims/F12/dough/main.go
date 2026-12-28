// Command dough counts yeast cells that double and double again. It is the
// simulation of F12, Chapter 1.
//
//	go run ./F12/dough -out F12/dough/out
//
// There are two doughs. In the first the food never runs out. In the second
// there is some sugar, and each new cell uses up one share of it. The less
// sugar is left, the slower the cells double.
//
// The program writes table.csv, result.txt and summary.json. With no -out it
// prints the result as text.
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

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "dough:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("dough", flag.ContinueOnError)
	fs.SetOutput(w)
	double := fs.Float64("double", 2, "the hours in which the cells double when there is plenty of sugar")
	hours := fs.Int("hours", 24, "the number of hours to follow")
	sugar := fs.Float64("sugar", 30, "the sugar in the second dough: the number of new cells that it feeds for each cell at the start")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case !(*double >= 0.5 && *double <= 48):
		return errors.New("-double must be from 0.5 to 48 hours")
	case *hours < 1 || *hours > 72:
		return errors.New("-hours must be from 1 to 72")
	case !(*sugar > 0 && *sugar <= 1e6):
		return errors.New("-sugar must be above 0 and at most 1000000")
	}

	free := grow(*double, math.Inf(1), *hours, 60)
	fed := grow(*double, *sugar, *hours, 60)

	var text strings.Builder
	fmt.Fprintf(&text, "One yeast cell at the start. The cells double every %s.\n\n", hoursOf(*double))
	fmt.Fprintf(&text, "  after       food never runs out     sugar for %s new cells     sugar left\n", num(*sugar))
	for h := 0; h <= *hours; h += 2 {
		fmt.Fprintf(&text, "%3d hours  %17s cells  %18s cells  %12.0f of 100\n", h, cells(free[h].cells), cells(fed[h].cells), 100*fed[h].sugar / *sugar)
	}
	fmt.Fprintf(&text, "\nWith food that never runs out, each doubling makes as many new cells as there were cells before.\nWith a limited amount of sugar the growth stops when the sugar is gone: no more than %s cells.\n", cells(1+*sugar))
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F12/dough -double %g -hours %d -sugar %g -out F12/dough/out\n", *double, *hours, *sugar)
	table := [][]string{{"hours", "cells_with_no_limit", "cells_with_limited_sugar", "sugar_left_percent"}}
	for h := range free {
		table = append(table, []string{strconv.Itoa(h), num(free[h].cells), num(fed[h].cells), num(100 * fed[h].sugar / *sugar)})
	}
	if err := writeCSV(filepath.Join(*out, "table.csv"), command, table); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "doubling_hours": *double, "hours": *hours, "sugar_for_new_cells": *sugar,
		"cells_at_the_end_with_no_limit": round(free[*hours].cells), "cells_at_the_end_with_limited_sugar": round(fed[*hours].cells),
		"most_cells_that_the_sugar_feeds": 1 + *sugar,
	})
}

// dough is what is in the dough at one moment, for one cell at the start. The
// sugar is counted as the number of new cells that it still feeds.
type dough struct{ cells, sugar float64 }

// grow follows a dough in small steps, and gives its state at each full hour.
// In one step the cells go through a part of a doubling. When only half of the
// sugar is left, the part is half as large. Each new cell takes its sugar away.
func grow(double, sugar float64, hours, stepsInAnHour int) []dough {
	now := dough{1, sugar}
	day := []dough{now}
	for range hours {
		for range stepsInAnHour {
			part := 1 / (double * float64(stepsInAnHour))
			if !math.IsInf(sugar, 1) {
				part *= now.sugar / sugar
			}
			born := min(now.cells*(math.Pow(2, part)-1), now.sugar)
			now.cells += born
			now.sugar -= born
		}
		day = append(day, now)
	}
	return day
}

func hoursOf(h float64) string {
	if h == 1 {
		return "hour"
	}
	return num(h) + " hours"
}

// cells writes how many cells there are for a reader: with one place after the point
// below 100, and with commas above 999.
func cells(n float64) string {
	if n < 99.95 && math.Abs(n-math.Round(n)) > 0.05 {
		return strconv.FormatFloat(n, 'f', 1, 64)
	}
	s := strconv.FormatFloat(math.Round(n), 'f', 0, 64)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
}

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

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
