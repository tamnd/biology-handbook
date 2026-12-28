// Command selection-ratio follows two clones of which the first has the
// relative fitness w. It is the simulation of E1, Chapter 5.
//
//	go run ./E1/selection-ratio -out E1/selection-ratio/out
//
// In each generation a cell of the first clone leaves w times as many
// offspring as a cell of the second. The place is full, so both numbers are
// then divided by the same total, and the two shares add to 1. That division
// does not change the ratio of the clones, so the ratio is multiplied by w in
// each generation. There is no chance in this model and no mutation.
//
// It writes clones.csv (for five values of w, the share of the first clone and
// the ratio of the first to the second) and summary.json (the generation in
// which the first clone passes one half). With no -out it prints a summary of
// one line for the w given.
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

// sweep holds the values of w in the output.
var sweep = []float64{0.95, 1, 1.02, 1.05, 1.2}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "selection-ratio:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("selection-ratio", flag.ContinueOnError)
	fs.SetOutput(w)
	fitness := fs.Float64("w", 1.05, "the relative fitness of the first clone, for the summary of one line")
	start := fs.Float64("start", 0.01, "the share of the first clone at the start")
	generations := fs.Int("generations", 300, "the number of generations")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a summary of one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*fitness > 0) || math.IsInf(*fitness, 1) {
		return errors.New("-w must be above 0")
	}
	if !(*start > 0 && *start < 1) {
		return errors.New("-start must be between 0 and 1")
	}
	if *generations < 1 {
		return errors.New("-generations must be at least 1")
	}

	if *out == "" {
		s := follow(*fitness, *start, *generations)
		last := s[len(s)-1]
		fmt.Fprintf(w, "w=%g start=%g: after %d generations the share is %s and the ratio is %s\n",
			*fitness, *start, *generations, num(last.first), num(last.first/last.second))
		return nil
	}

	head := []string{"generation"}
	rows := make([][]string, *generations+1)
	for g := range rows {
		rows[g] = []string{strconv.Itoa(g)}
	}
	half := map[string]any{}
	for _, f := range sweep {
		head = append(head, fmt.Sprintf("share_w_%g", f), fmt.Sprintf("ratio_w_%g", f))
		key := fmt.Sprintf("w_%g", f)
		half[key] = nil // the clone does not pass one half in these generations
		for g, s := range follow(f, *start, *generations) {
			rows[g] = append(rows[g], num(s.first), num(s.first/s.second))
			if s.first > 0.5 && half[key] == nil {
				half[key] = g
			}
		}
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./E1/selection-ratio -start %g -generations %d -out E1/selection-ratio/out\n",
		*start, *generations)
	if err := writeCSV(filepath.Join(*out, "clones.csv"), command, append([][]string{head}, rows...)); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "start": *start, "generations": *generations,
		"first_generation_above_one_half": half,
	})
}

// shares holds the share of each clone. The program keeps both, because 1 minus
// a share near 1 loses digits.
type shares struct{ first, second float64 }

// next is one generation: the first clone grows by w, the second by 1, and the
// total goes back to 1.
func next(s shares, w float64) shares {
	total := w*s.first + s.second
	return shares{w * s.first / total, s.second / total}
}

// follow is the shares in the generations 0, 1, ..., generations.
func follow(w, start float64, generations int) []shares {
	s := shares{start, 1 - start}
	all := []shares{s}
	for range generations {
		s = next(s, w)
		all = append(all, s)
	}
	return all
}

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
