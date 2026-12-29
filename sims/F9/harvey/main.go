// Command harvey makes William Harvey's sum: how much blood does a heart send
// out in one hour? It is the simulation of F9, Chapter 2.
//
//	go run ./F9/harvey -out F9/harvey/out
//
// The strokes in one minute and the blood of one stroke go in. The litres of
// one hour come out, beside the blood that a body holds and the food of a day.
// The first numbers are round values of today for a heart at rest. Harvey's own
// numbers of 1628 were lower, and the program makes his sums too, in his units.
//
// There is no chance in this program. It is a sum and no test of health.
//
// The program writes flow.csv, harvey1628.csv, result.txt and summary.json.
// With no -out it prints the result as text.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "harvey:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("harvey", flag.ContinueOnError)
	fs.SetOutput(w)
	strokes := fs.Float64("strokes", 70, "the strokes of the heart in one minute")
	stroke := fs.Float64("stroke", 70, "the blood of one stroke, in millilitres")
	blood := fs.Float64("blood", 5, "the blood that the body holds, in litres")
	food := fs.Float64("food", 3, "the food and drink of one day, in litres (a round number that we chose)")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case !(*strokes >= 1 && *strokes <= 1000):
		return errors.New("-strokes must be from 1 to 1000")
	case !(*stroke >= 0.01 && *stroke <= 1000):
		return errors.New("-stroke must be from 0.01 to 1000")
	case !(*blood >= 0.01 && *blood <= 1000):
		return errors.New("-blood must be from 0.01 to 1000")
	case !(*food >= 0.01 && *food <= 1000):
		return errors.New("-food must be from 0.01 to 1000")
	}

	hour := litres(*strokes, *stroke, 60)
	day := litres(*strokes, *stroke, 24*60)
	round := *blood * 1000 / (*strokes * *stroke) // minutes
	least := *blood * 1000 / (*strokes * 60)      // millilitres

	var text strings.Builder
	fmt.Fprintf(&text, "A heart makes %s strokes in one minute and sends out %s mL at each stroke.\nThe body holds %s L of blood.\n\n", num(*strokes), num(*stroke), num(*blood))
	fmt.Fprintf(&text, "%-10s %10s %10s   %s\n", "time", "strokes", "litres", "times the blood of the body")
	for _, r := range []struct {
		name    string
		minutes float64
	}{{"1 minute", 1}, {"1 hour", 60}, {"1 day", 24 * 60}} {
		l := litres(*strokes, *stroke, r.minutes)
		fmt.Fprintf(&text, "%-10s %10s %10s   %.1f\n", r.name, num(*strokes*r.minutes), num(l), l / *blood)
	}
	fmt.Fprintf(&text, "\nAs much blood as the body holds goes through the heart in %.0f seconds.\n", 60*round)
	fmt.Fprintf(&text, "With only %.2f mL at each stroke, it would still go through in one hour.\n", least)
	fmt.Fprintf(&text, "The food and drink of a day are about %s L, and the heart sends out %s L in a day.\n", num(*food), num(day))
	if day > *food && hour > *blood {
		text.WriteString("Food cannot make this blood, and the body cannot hold it. The same blood must come back.\n")
	}
	text.WriteString("\nHarvey's own sums of 1628: 1,000 strokes in half an hour, in his units\n(8 drachms are 1 ounce, and 12 ounces are 1 pound)\n\n")
	old := [][]string{{"drachms_at_one_stroke", "strokes", "pounds", "ounces"}}
	for _, d := range []int{1, 2, 4, 8} {
		pounds, ounces := pharmacy(1000 * d)
		old = append(old, []string{strconv.Itoa(d), "1000", strconv.Itoa(pounds), strconv.Itoa(ounces)})
		name := "drachms"
		if d == 1 {
			name = "drachm "
		}
		fmt.Fprintf(&text, "%d %s at one stroke: %2d pounds %2d ounces\n", d, name, pounds, ounces)
	}
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# calculated: go run ./F9/harvey -strokes %s -stroke %s -blood %s -food %s -out F9/harvey/out\n", num(*strokes), num(*stroke), num(*blood), num(*food))
	flow := [][]string{{"minute", "strokes", "litres", "times_the_blood_of_the_body"}}
	for m := 0; m <= 60; m++ {
		l := litres(*strokes, *stroke, float64(m))
		flow = append(flow, []string{strconv.Itoa(m), num(*strokes * float64(m)), num(l), num(l / *blood)})
	}
	if err := writeCSV(filepath.Join(*out, "flow.csv"), command, flow); err != nil {
		return err
	}
	if err := writeCSV(filepath.Join(*out, "harvey1628.csv"), command, old); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"strokes_in_one_minute": *strokes, "millilitres_at_one_stroke": *stroke, "blood_of_the_body_litres": *blood, "food_of_a_day_litres": *food,
		"litres_in_one_hour": hour, "litres_in_one_day": day,
		"seconds_for_the_blood_of_the_body": num(60 * round), "least_stroke_for_one_hour_millilitres": num(least),
	})
}

// litres is the blood that the heart sends out in so many minutes.
func litres(strokes, stroke, minutes float64) float64 {
	return strokes * minutes * stroke / 1000
}

// pharmacy turns drachms into whole pounds and ounces of the pharmacy, as
// Harvey does: 8 drachms are 1 ounce, and 12 ounces are 1 pound. The drachms of
// his sums make whole ounces.
func pharmacy(drachms int) (pounds, ounces int) {
	ounces = drachms / 8
	return ounces / 12, ounces % 12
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
