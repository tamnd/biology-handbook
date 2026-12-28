// Command bucket follows the young mosquitoes in a bucket of rain water. It is
// the simulation of F12, Chapter 7.
//
//	go run ./F12/bucket -out F12/bucket/out
//
// Young mosquitoes hatch in the water. They live there until they have wings
// and leave. There are two buckets with the same young in them. Nobody touches
// the first. The second is emptied and scrubbed every seven days, and all young
// that are still in the water are gone.
//
// The days that a young one needs are measured: Couret, Dotson and Benedict
// (2014, couret2014 in refs/), Table 3, for the mosquito Aedes aegypti. The
// number of young that hatch in a day is made up.
//
// The program writes diary.csv, temperatures.csv, needed.csv, every.csv,
// result.txt and summary.json. With no -out it prints the result as text.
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

// measured has the mean number of days from hatching to wings, from Table 3 of
// Couret and others (2014). The young grow fastest with the most food, which is
// their diet of 8 percent. The other column is the mean over their four diets
// and four levels of crowding.
var measured = []struct {
	celsius              int
	plentyOfFood, allFed float64
}{
	{21, 13.37, 16.23},
	{24, 9.98, 13.16},
	{27, 8.45, 11.51},
	{30, 7.18, 9.92},
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "bucket:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("bucket", flag.ContinueOnError)
	fs.SetOutput(w)
	celsius := fs.Int("temperature", 30, "the temperature of the water in °C: 21, 24, 27 or 30")
	days := fs.Float64("days", 0, "the days from hatching to wings; with 0, the measured days for the temperature, with plenty of food")
	spread := fs.Float64("spread", 0, "how much the young differ: the standard deviation of their days, from 0 to 2")
	every := fs.Int("every", 7, "the second bucket is emptied each time after this many days")
	weeks := fs.Int("weeks", 8, "the number of weeks to follow")
	hatch := fs.Int("hatch", 10, "the number of young that hatch in each bucket in a day")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the result as text")
	if err := fs.Parse(args); err != nil {
		return err
	}
	need := *days
	if need == 0 {
		for _, m := range measured {
			if m.celsius == *celsius {
				need = m.plentyOfFood
			}
		}
	}
	switch {
	case need == 0:
		return errors.New("-temperature must be 21, 24, 27 or 30; for another one, give the days with -days")
	case !(need >= 1 && need <= 60):
		return errors.New("-days must be from 1 to 60")
	case !(*spread >= 0 && *spread <= 2):
		return errors.New("-spread must be from 0 to 2")
	case *every < 1 || *every > 60:
		return errors.New("-every must be from 1 to 60")
	case *weeks < 1 || *weeks > 52 || *hatch < 1 || *hatch > 1000:
		return errors.New("-weeks must be from 1 to 52 and -hatch from 1 to 1000")
	}

	end := 7 * *weeks
	young := brood(rand.New(rand.NewPCG(*seed, 1)), end, *hatch, need, *spread)
	alone, emptied := left(young, 0, end), left(young, *every, end)

	var text strings.Builder
	fmt.Fprintf(&text, "Two buckets of rain water. In each one %d young mosquitoes hatch every day for %d weeks: %d in all.\nEach young one needs %s days in the water before it has wings.\n", *hatch, *weeks, len(young), num(need))
	if *spread > 0 {
		fmt.Fprintf(&text, "They are not all alike: for about two of three, the days differ from this by %s or less.\n", num(*spread))
	}
	fmt.Fprintf(&text, "\nThe bucket that nobody touches:               %4d fly away\n%-45s %4d fly away\n",
		alone, fmt.Sprintf("The bucket that is emptied every %d days:", *every), emptied)
	if *spread == 0 && need >= float64(*every) {
		fmt.Fprintf(&text, "\nThe young need %s days, and they never have more than %d. So none gets wings.\n", num(need), *every)
		if some := 100 * escape(need, 1, *every); some >= 0.5 {
			fmt.Fprintf(&text, "In real life the young are not all alike. If two of three need up to a day more or less, about %.0f in 100 get away.\n", some)
		}
	}
	if *out == "" {
		_, err := io.WriteString(w, text.String())
		return err
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./F12/bucket -temperature %d -days %g -spread %g -every %d -weeks %d -hatch %d -seed %d -out F12/bucket/out\n", *celsius, *days, *spread, *every, *weeks, *hatch, *seed)

	diary := [][]string{{"day", "in_the_water_untouched", "flown_away_untouched", "in_the_water_emptied", "flown_away_emptied"}}
	for d := 0; d <= end; d++ {
		in, gone := evening(young, 0, d)
		in2, gone2 := evening(young, *every, d)
		diary = append(diary, []string{strconv.Itoa(d), strconv.Itoa(in), strconv.Itoa(gone), strconv.Itoa(in2), strconv.Itoa(gone2)})
	}

	temperatures := [][]string{{"temperature_c", "food", "days_needed", "hatched", "flown_away_untouched", "flown_away_emptied"}}
	for _, m := range measured {
		for _, f := range []struct {
			name string
			days float64
		}{{"plenty", m.plentyOfFood}, {"mean of all", m.allFed}} {
			b := brood(rand.New(rand.NewPCG(*seed, 1)), end, *hatch, f.days, 0)
			temperatures = append(temperatures, []string{strconv.Itoa(m.celsius), f.name, num(f.days), strconv.Itoa(len(b)),
				strconv.Itoa(left(b, 0, end)), strconv.Itoa(left(b, *every, end))})
		}
	}

	// How many of 100 get away from a bucket that is emptied, when they need 4
	// days, 5 days and so on: all alike, and with a spread of one day.
	byNeed := [][]string{{"days_needed", "of_100_all_alike", "of_100_with_a_spread_of_1_day"}}
	for d := 4; d <= 12; d++ {
		byNeed = append(byNeed, []string{strconv.Itoa(d), num(100 * escape(float64(d), 0, *every)), num(100 * escape(float64(d), 1, *every))})
	}
	byEvery := [][]string{{"emptied_every_days", "flown_away", "of_100_all_alike", "of_100_with_a_spread_of_1_day"}}
	for d := 1; d <= 14; d++ {
		byEvery = append(byEvery, []string{strconv.Itoa(d), strconv.Itoa(left(young, d, end)), num(100 * escape(need, 0, d)), num(100 * escape(need, 1, d))})
	}

	for name, rows := range map[string][][]string{"diary.csv": diary, "temperatures.csv": temperatures, "needed.csv": byNeed, "every.csv": byEvery} {
		if err := writeCSV(filepath.Join(*out, name), command, rows); err != nil {
			return err
		}
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text.String()), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "days_needed": need, "spread_days": *spread, "emptied_every_days": *every, "weeks": *weeks, "hatched": len(young), "seed": *seed,
		"source_of_the_days": "couret2014, Table 3", "flown_away_untouched": alone, "flown_away_emptied": emptied,
		"of_100_when_the_young_differ_by_1_day": math.Round(1e4*escape(need, 1, *every)) / 100,
	})
}

// mosquito is one young one: the day on which it hatches, with a fraction for
// the hour, and the days that it needs to get wings.
type mosquito struct{ hatched, needs float64 }

// brood makes the young that hatch in one bucket. They hatch at any hour of
// the day.
func brood(rng *rand.Rand, days, perDay int, need, spread float64) []mosquito {
	var young []mosquito
	for day := range days {
		for range perDay {
			m := mosquito{float64(day) + rng.Float64(), need}
			if spread > 0 {
				m.needs = max(0, need+spread*rng.NormFloat64())
			}
			young = append(young, m)
		}
	}
	return young
}

// fate gives the day on which a young one leaves the water, and whether it
// flies away. A bucket that is emptied every so many days takes it on the next
// of these days, if it has no wings before. With every = 0 nobody empties the
// bucket.
func (m mosquito) fate(every int) (day float64, flies bool) {
	wings := m.hatched + m.needs
	if every == 0 {
		return wings, true
	}
	next := (math.Floor(m.hatched/float64(every)) + 1) * float64(every)
	if wings < next {
		return wings, true
	}
	return next, false
}

// left counts the young that fly away up to the end.
func left(young []mosquito, every, end int) int {
	_, gone := evening(young, every, end)
	return gone
}

// evening gives the young in the water and all that have flown away, at the end
// of a day. When the bucket is emptied on that day, this is done.
func evening(young []mosquito, every, day int) (in, gone int) {
	for _, m := range young {
		if m.hatched > float64(day) {
			continue
		}
		when, flies := m.fate(every)
		if when > float64(day) {
			in++
		} else if flies {
			gone++
		}
	}
	return in, gone
}

// escape is the exact share of the young that fly away from a bucket that is
// emptied, when they hatch evenly through the days. A young one that needs t
// days gets away when it hatches in the first every - t days after the bucket
// was emptied. With a spread, this is the mean over a normal distribution.
func escape(need, spread float64, every int) float64 {
	room := float64(every) - need
	if spread == 0 {
		return max(0, room) / float64(every)
	}
	z := room / spread
	return (room*0.5*math.Erfc(-z/math.Sqrt2) + spread*math.Exp(-z*z/2)/math.Sqrt(2*math.Pi)) / float64(every)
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
