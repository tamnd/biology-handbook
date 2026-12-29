// Command strip-scale turns ages into places on a paper strip that stands for the
// history of the Earth. It is a simulation of E4, Chapter 1.
//
//	go run ./E4/strip-scale -out E4/strip-scale/out
//	go run ./E4/strip-scale "the asteroid=66" 0.3
//
// The strip starts with the Earth and ends today. Equal times have equal lengths,
// so an event t million years ago lies at the distance
//
//	length x t / age of the Earth
//
// from the end. The default strip is 10 metres long and stands for 4,540 million
// years. The events of the default list are the starts of the main units of the
// International Chronostratigraphic Chart, version 2026/06. There is no chance in
// this program.
//
// It writes strip.csv and summary.json. With no -out it prints the table only.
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
	"sort"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "strip-scale:", err)
		os.Exit(1)
	}
}

// event is a mark on the strip. The age and its range are in million years, and
// a range of 0 means that the list gives none.
type event struct {
	name        string
	age, within float64
}

// chart is the default list: the starts of the units on the chart 2026/06, with
// the Earth at 4,540 and the mark of 300,000 years.
var chart = []event{
	{"the Earth forms", 4540, 0},
	{"Archean starts", 4031, 3},
	{"Proterozoic starts", 2500, 0},
	{"Cryogenian starts", 720, 0},
	{"Ediacaran starts", 635, 0},
	{"Cambrian starts", 538.8, 0.6},
	{"Ordovician starts", 486.85, 1.5},
	{"Silurian starts", 443.1, 0.9},
	{"Devonian starts", 419.62, 1.36},
	{"Carboniferous starts", 358.86, 0.19},
	{"Permian starts", 298.9, 0.15},
	{"Triassic starts", 251.902, 0.024},
	{"Jurassic starts", 201.4, 0.2},
	{"Cretaceous starts", 143.1, 0.6},
	{"Paleogene starts", 66, 0},
	{"Neogene starts", 23.04, 0},
	{"Quaternary starts", 2.58, 0},
	{"300,000 years ago", 0.3, 0},
	{"Holocene starts", 0.0117, 0},
}

// strip has a length in metres and stands for an age in million years.
type strip struct{ length, age float64 }

// fromEnd is the distance of an event from the end of the strip, in millimetres.
func (s strip) fromEnd(age float64) float64 { return 1000 * s.length * age / s.age }

// years is the time in one millimetre, in years.
func (s strip) years() float64 { return s.age * 1e6 / (1000 * s.length) }

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("strip-scale", flag.ContinueOnError)
	fs.SetOutput(w)
	fs.Usage = func() {
		fmt.Fprintln(w, "strip-scale [flags] [age or name=age, in million years]")
		fs.PrintDefaults()
	}
	length := fs.Float64("length", 10, "the length of the strip, in metres")
	earth := fs.Float64("earth", 4540, "the time that the strip stands for, in million years")
	out := fs.String("out", "", "the folder for the output; with none, the program prints its table only")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*length >= 0.01 && *length <= 1e8) {
		return errors.New("-length must be from 0.01 to 100,000,000 metres")
	}
	if !(*earth >= 0.001 && *earth <= 20000) {
		return errors.New("-earth must be from 0.001 to 20,000 million years")
	}
	s := strip{*length, *earth}
	events, given := chart, fs.NArg() > 0
	if given {
		events = nil
		for _, a := range fs.Args() {
			e, err := read(a)
			if err != nil {
				return err
			}
			events = append(events, e)
		}
	}
	marks := make([]event, 0, len(events))
	for _, e := range events {
		if e.age <= s.age {
			marks = append(marks, e)
		} else if given {
			return fmt.Errorf("%s: %s million years is more than the strip holds", e.name, plain(e.age))
		}
	}
	sort.SliceStable(marks, func(i, j int) bool { return marks[i].age > marks[j].age })

	fmt.Fprintf(w, "A strip of %s metres stands for %s million years. One millimetre is %s years.\n\n", plain(s.length), plain(s.age), plain(three(s.years())))
	fmt.Fprintf(w, "%-22s %18s %10s %16s %16s\n", "event", "million years ago", "range", "from the end", "range on strip")
	rows := [][]string{{"event", "million_years_ago", "plus_or_minus", "mm_from_the_end", "m_from_the_start", "plus_or_minus_mm"}}
	for _, e := range marks {
		d, span, onStrip := s.fromEnd(e.age), "", ""
		row := []string{e.name, plainCSV(e.age), "", num(d), num((1000*s.length - d) / 1000), ""}
		if e.within > 0 {
			span, onStrip = "± "+plain(e.within), "± "+size(s.fromEnd(e.within))
			row[2], row[5] = plainCSV(e.within), num(s.fromEnd(e.within))
		}
		rows = append(rows, row)
		fmt.Fprintf(w, "%-22s %18s %10s %16s %16s\n", e.name, plain(e.age), span, size(d), onStrip)
	}
	if *out == "" {
		return nil
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# computed, with no chance: go run ./E4/strip-scale -length %g -earth %g", s.length, s.age)
	if given {
		comment += " " + strings.Join(fs.Args(), " ")
	}
	if err := writeCSV(filepath.Join(*out, "strip.csv"), comment+" -out E4/strip-scale/out\n", rows); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"length_metres": s.length, "million_years": s.age, "years_in_one_millimetre": round(s.years()), "events": len(marks),
		"mm_for_300000_years": round(s.fromEnd(0.3)), "mm_for_66_million_years": round(s.fromEnd(66)), "mm_for_538.8_million_years": round(s.fromEnd(538.8)),
	})
}

// read takes "66" or "the asteroid=66".
func read(text string) (event, error) {
	name, number := "your event", text
	if i := strings.LastIndex(text, "="); i >= 0 {
		name, number = strings.TrimSpace(text[:i]), text[i+1:]
	}
	age, err := strconv.ParseFloat(strings.TrimSpace(number), 64)
	if err != nil || !(age >= 0) || math.IsInf(age, 0) {
		return event{}, fmt.Errorf("%q is not an age in million years; write 66 or \"the asteroid=66\"", text)
	}
	return event{name, age, 0}, nil
}

// size writes a length given in millimetres with three significant digits, in the
// unit that a ruler would use.
func size(mm float64) string {
	x := three(mm)
	switch {
	case x >= 1e6:
		return plain(three(mm/1e6)) + " km"
	case x >= 1000:
		return plain(three(mm/1000)) + " m"
	case x >= 10:
		return plain(three(mm/10)) + " cm"
	case x >= 0.01 || x == 0:
		return plain(x) + " mm"
	}
	return plain(three(mm*1000)) + " micrometres"
}

// three rounds to three significant digits.
func three(x float64) float64 {
	y, _ := strconv.ParseFloat(strconv.FormatFloat(x, 'g', 3, 64), 64)
	return y
}

// plain writes a number with a comma between thousands and with no exponent.
func plain(x float64) string {
	s, rest := plainCSV(x), ""
	if i := strings.Index(s, "."); i >= 0 {
		s, rest = s[:i], s[i:]
	}
	for i := len(s) - 3; i > 0; i -= 3 {
		s = s[:i] + "," + s[i:]
	}
	return s + rest
}

func plainCSV(x float64) string { return strconv.FormatFloat(x, 'f', -1, 64) }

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
