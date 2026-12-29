// Command heatkill lets the cells in a flask die one by one, each by chance.
// It is the simulation of B1, Chapter 8.
//
//	go run ./B1/heatkill -out B1/heatkill/out
//
// The cells are spores of a harmless spore former that is made up. One hit
// kills a cell. At each moment each living cell has the same chance of a hit,
// whatever happened before. The decimal reduction time D is the time after
// which a tenth of the cells is expected to be alive. The person who runs the
// program types it, and the default is a round number that belongs to no
// microbe, no food and no real process.
//
// The program follows many flasks with the same number of cells. After n
// decimal reduction times the share of living cells should be 10^-n. Where
// less than one cell for each flask is left, the share becomes a chance: some
// flasks still hold a living cell, and most hold none.
//
// It writes survival.csv, result.txt and summary.json. With no -out it prints
// the result as text.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

const looks = 4 // the times that the program looks in each decimal reduction time

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "heatkill:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("heatkill", flag.ContinueOnError)
	fs.SetOutput(w)
	var k kind
	seed := fs.Uint64("seed", 20270108, "the seed of the random numbers")
	fs.Float64Var(&k.d, "d", 2, "the decimal reduction time in minutes, a made-up number")
	cells := fs.Int("cells", 1000, "the living cells in each flask at the start")
	flasks := fs.Int("flasks", 1000, "the number of flasks")
	steps := fs.Int("steps", 6, "the number of decimal reduction times to follow")
	fs.Float64Var(&k.tough, "tough", 0, "the share of tough cells, from 0 to 1")
	fs.Float64Var(&k.times, "times", 5, "how many times as long the decimal reduction time of the tough cells is")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case !(k.d > 0 && k.d <= 1e6):
		return errors.New("-d must be above 0 and at most 1000000 minutes")
	case *cells < 1 || *flasks < 1 || *cells > 1e8 || *flasks > 1e8 || *cells**flasks > 1e8:
		return errors.New("-cells and -flasks must be at least 1, and at most 100000000 when multiplied")
	case *steps < 1 || *steps > 12:
		return errors.New("-steps must be from 1 to 12")
	case !(k.tough >= 0 && k.tough <= 1):
		return errors.New("-tough must be from 0 to 1")
	case !(k.times >= 1 && k.times <= 1000):
		return errors.New("-times must be from 1 to 1000")
	}

	rows := follow(rand.New(rand.NewPCG(*seed, 1)), k, *cells, *flasks, *steps)
	text := report(k, rows, *cells, *flasks)
	if *out == "" {
		_, err := io.WriteString(w, text)
		return err
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./B1/heatkill -seed %d -d %g -cells %d -flasks %d -steps %d -tough %g -times %g -out B1/heatkill/out\n",
		*seed, k.d, *cells, *flasks, *steps, k.tough, k.times)
	if err := writeCSV(filepath.Join(*out, "survival.csv"), command, table(rows)); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text), 0o644); err != nil {
		return err
	}
	var full []map[string]any
	for i := 0; i < len(rows); i += looks {
		r := rows[i]
		full = append(full, map[string]any{"n": r.n, "minutes": r.minutes, "alive_first_flask": r.first, "alive_all_flasks": r.alive,
			"share_alive": r.share, "expected_share": r.expected, "flasks_with_a_living_cell": r.withAny, "expected_flasks": r.expectedAny})
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "seed": *seed, "decimal_reduction_minutes": k.d, "cells_in_a_flask": *cells, "flasks": *flasks,
		"tough_share": k.tough, "tough_times": k.times, "after_n_decimal_reduction_times": full,
	})
}

// kind is a kind of cell. A share of the cells may be tough: their decimal
// reduction time is some times as long.
type kind struct{ d, tough, times float64 }

// life is the time until the hit that kills one cell. With the same chance in
// each moment, the share 10^(-t/d) lives longer than t. So the program draws a
// share by chance and looks up the time that belongs to it.
func (k kind) life(rng *rand.Rand) float64 {
	d := k.d
	if k.tough > 0 && rng.Float64() < k.tough {
		d *= k.times
	}
	return -d * math.Log10(1-rng.Float64()) // 1 - Float64 is above 0
}

// alive is the share of the cells that is expected to live after n decimal
// reduction times: 10^-n when all cells are alike.
func (k kind) alive(n float64) float64 {
	return (1-k.tough)*math.Pow(10, -n) + k.tough*math.Pow(10, -n/k.times)
}

// heat follows one flask, cell after cell. It gives the number of living cells
// at each look: at the start, and then every quarter of d.
func (k kind) heat(rng *rand.Rand, cells, steps int) []int {
	living := make([]int, steps*looks+1)
	for range cells {
		looksAlive := math.Ceil(k.life(rng) / k.d * looks) // the looks before the hit
		for i := range min(len(living), int(min(looksAlive, 1e6))) {
			living[i]++
		}
	}
	living[0] = cells
	return living
}

// row is what the program sees at one look.
type row struct {
	n, minutes      float64 // the time in decimal reduction times and in minutes
	first           int     // the living cells in the first flask
	alive           int     // the living cells in all flasks together
	share, expected float64 // the share of all cells that lives
	withAny         int     // the flasks with at least one living cell
	expectedAny     float64
}

// follow heats all flasks and adds them up.
func follow(rng *rand.Rand, k kind, cells, flasks, steps int) []row {
	rows := make([]row, steps*looks+1)
	for f := range flasks {
		for i, living := range k.heat(rng, cells, steps) {
			if f == 0 {
				rows[i].first = living
			}
			rows[i].alive += living
			if living > 0 {
				rows[i].withAny++
			}
		}
	}
	for i := range rows {
		r := &rows[i]
		r.n = float64(i) / looks
		r.minutes = r.n * k.d
		r.share = float64(r.alive) / float64(cells*flasks)
		r.expected = k.alive(r.n)
		r.expectedAny = float64(flasks) * (1 - math.Pow(1-r.expected, float64(cells)))
	}
	return rows
}

func report(k kind, rows []row, cells, flasks int) string {
	var t strings.Builder
	fmt.Fprintf(&t, "Spores of a harmless spore former, made up and simulated.\n")
	fmt.Fprintf(&t, "%s flasks with %s living cells each. Decimal reduction time D: %s minutes.\n", whole(flasks), whole(cells), num(k.d))
	expected := "10^-n"
	if k.tough > 0 {
		fmt.Fprintf(&t, "Tough cells: %s of 100, with a D that is %s times as long.\n", num(100*k.tough), num(k.times))
		expected = "expected"
	}
	fmt.Fprintf(&t, "\n  n   minutes   living in the   living in     share of all    %-9s   flasks with a\n", expected)
	fmt.Fprintf(&t, "                first flask     all flasks    cells alive                 living cell\n")
	for i := 0; i < len(rows); i += looks {
		r := rows[i]
		fmt.Fprintf(&t, "%3g  %8s  %14s  %11s  %13s   %-10s  %13s\n", r.n, num(r.minutes), whole(r.first), whole(r.alive), short(r.share), short(r.expected), whole(r.withAny))
	}
	return t.String()
}

func table(rows []row) [][]string {
	lines := [][]string{{"n", "minutes", "alive_first_flask", "alive_all_flasks", "share_alive", "expected_share", "flasks_with_a_living_cell", "expected_flasks"}}
	for _, r := range rows {
		lines = append(lines, []string{num(r.n), num(r.minutes), strconv.Itoa(r.first), strconv.Itoa(r.alive),
			num(r.share), num(r.expected), strconv.Itoa(r.withAny), num(r.expectedAny)})
	}
	return lines
}

// whole writes a whole number with commas.
func whole(n int) string {
	s := strconv.Itoa(n)
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s
}

// short writes a share with three significant digits and no power of ten.
func short(x float64) string {
	if x == 0 {
		return "0"
	}
	places := max(0, 2-int(math.Floor(math.Log10(x))))
	s := strconv.FormatFloat(x, 'f', places, 64)
	if strings.Contains(s, ".") {
		s = strings.TrimRight(strings.TrimRight(s, "0"), ".")
	}
	return s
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
