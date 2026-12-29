// Command flowfick finds the output of the heart from the use of oxygen, after
// the idea of Adolf Fick. It is the simulation of A2, Chapter 10.
//
//	go run ./A2/flowfick -out A2/flowfick/out
//
// Each litre of blood that passes the lungs takes up some oxygen: what it holds
// in the arteries, less what it held when it came back in the veins. All the
// oxygen that the body takes up goes this way. So
//
//	output of the heart = oxygen taken up in a minute / oxygen taken up by a litre
//
// The program then asks how well the three measurements must be made. It
// repeats them many times, each time with an error by chance (a normal
// distribution), and looks at the spread of the answer.
//
// The standard numbers are round numbers for an adult at rest. The error of 2
// percent is made up. This is a teaching model, no medical instrument, and it
// gives no advice.
//
// It writes flow.csv (the output against the use of oxygen, for three
// differences), repeats.csv (the answers of the repeated measurement),
// spread.csv (their spread for five differences), result.txt (the text that it
// prints) and summary.json. With no -out it only prints the text.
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
	"slices"
	"strconv"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "flowfick:", err)
		os.Exit(1)
	}
}

// body holds the use of oxygen in mL each minute, and the oxygen in a litre of
// blood in the arteries and in the mixed blood of the veins, in mL.
type body struct{ uptake, arterial, venous float64 }

// differences are the columns of flow.csv, in mL of oxygen in a litre.
var differences = []float64{50, 100, 150}

// tableError is the error in percent for spread.csv, where only the difference
// changes and the arteries hold 200 mL in a litre.
const tableError = 2.0

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("flowfick", flag.ContinueOnError)
	fs.SetOutput(w)
	uptake := fs.Float64("uptake", 250, "the oxygen that the body takes up, in mL each minute")
	arterial := fs.Float64("arterial", 200, "the oxygen in the blood of the arteries, in mL for each litre")
	venous := fs.Float64("venous", 150, "the oxygen in the mixed blood of the veins, in mL for each litre")
	rate := fs.Float64("rate", 70, "the beats of the heart in a minute")
	percent := fs.Float64("error", 2, "the error of each of the three measurements, in percent (one standard deviation)")
	repeats := fs.Int("repeats", 10000, "how many times the measurement is repeated")
	seed := fs.Uint64("seed", 20270101, "the start of the random numbers")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	b := body{*uptake, *arterial, *venous}
	if !(b.uptake >= 1 && b.uptake <= 10000 && *rate >= 1 && *rate <= 300) {
		return errors.New("-uptake must be from 1 to 10000, and -rate from 1 to 300")
	}
	if !(b.venous >= 0 && b.arterial > b.venous && b.arterial <= 400) {
		return errors.New("-venous must be from 0 up to a number below -arterial, and -arterial at most 400")
	}
	if !(*percent >= 0 && *percent <= 10) || *repeats < 100 || *repeats > 1000000 {
		return errors.New("-error must be from 0 to 10, and -repeats from 100 to 1000000")
	}
	if b.noise(*percent) > b.difference()/5 {
		return errors.New("the error is too large for a difference this small: take a smaller -error")
	}
	rng := rand.New(rand.NewPCG(*seed, 1))
	list := b.repeat(*percent, *repeats, rng)
	text := b.report(*rate, *percent, list)
	fmt.Fprint(w, text)
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from round and made-up numbers: go run ./A2/flowfick -uptake %g -arterial %g -venous %g -rate %g -error %g -repeats %d -seed %d -out A2/flowfick/out\n",
		b.uptake, b.arterial, b.venous, *rate, *percent, *repeats, *seed)
	flow := [][]string{{"uptake_mL_per_min", "output_L_per_min_difference_50", "output_L_per_min_difference_100", "output_L_per_min_difference_150"}}
	for use := 100.0; use <= 3000; use += 50 {
		row := []string{num(use)}
		for _, d := range differences {
			row = append(row, num(body{use, d, 0}.output()))
		}
		flow = append(flow, row)
	}
	spread := [][]string{{"error_percent", "difference_mL_per_L", "output_L_per_min", "low_2.5_percent", "high_97.5_percent", "spread_percent_of_output"}}
	for _, d := range []float64{40, 50, 75, 100, 150} {
		one := body{b.uptake, 200, 200 - d}
		answers := one.repeat(tableError, *repeats, rng)
		low, high := middle(answers)
		spread = append(spread, []string{num(tableError), num(d), num(one.output()), num(low), num(high), num(100 * (high - low) / 2 / one.output())})
	}
	for name, rows := range map[string][][]string{"flow.csv": flow, "spread.csv": spread, "repeats.csv": bins(list, b.output()/50)} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text), 0o644); err != nil {
		return err
	}
	low, high := middle(list)
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "uptake": b.uptake, "arterial": b.arterial, "venous": b.venous, "rate": *rate,
		"error_percent": *percent, "repeats": *repeats, "seed": *seed,
		"output": round(b.output()), "each_beat_mL": round(1000 * b.output() / *rate),
		"low_2.5_percent": round(low), "high_97.5_percent": round(high),
	})
}

func (b body) difference() float64 { return b.arterial - b.venous }

// output is the flow in litres each minute.
func (b body) output() float64 { return b.uptake / b.difference() }

// noise is the standard deviation of the difference when both contents have an
// error of some percent. The errors do not know of each other, so their
// squares add.
func (b body) noise(percent float64) float64 {
	return percent / 100 * math.Hypot(b.arterial, b.venous)
}

// repeat makes the three measurements n times, each with its own error, and
// gives the n answers in order of size.
func (b body) repeat(percent float64, n int, rng *rand.Rand) []float64 {
	measure := func(x float64) float64 { return x * (1 + percent/100*rng.NormFloat64()) }
	list := make([]float64, n)
	for i := range list {
		list[i] = body{measure(b.uptake), measure(b.arterial), measure(b.venous)}.output()
	}
	slices.Sort(list)
	return list
}

// middle gives the two ends of the middle 95 percent of an ordered list.
func middle(list []float64) (low, high float64) {
	n := len(list)
	return list[n*25/1000], list[n-1-n*25/1000]
}

// bins counts the answers in classes of one width.
func bins(list []float64, width float64) [][]string {
	counts := map[int]int{}
	for _, x := range list {
		counts[int(math.Floor(x/width))]++
	}
	rows := [][]string{{"output_from", "output_to", "share"}}
	first, last := int(math.Floor(list[0]/width)), int(math.Floor(list[len(list)-1]/width))
	for i := first; i <= last; i++ {
		rows = append(rows, []string{num(float64(i) * width), num(float64(i+1) * width), num(float64(counts[i]) / float64(len(list)))})
	}
	return rows
}

// report is the text for the reader.
func (b body) report(rate, percent float64, list []float64) string {
	var t strings.Builder
	low, high := middle(list)
	fmt.Fprintf(&t, "Oxygen that the body takes up:           %6g mL each minute\n", b.uptake)
	fmt.Fprintf(&t, "Oxygen in the blood of the arteries:     %6g mL in each litre\n", b.arterial)
	fmt.Fprintf(&t, "Oxygen in the mixed blood of the veins:  %6g mL in each litre\n", b.venous)
	fmt.Fprintf(&t, "Oxygen that each litre leaves behind:    %6g mL\n\n", b.difference())
	fmt.Fprintf(&t, "Output of the heart: %g / %g = %.2f litres each minute.\n", b.uptake, b.difference(), b.output())
	fmt.Fprintf(&t, "With %g beats in a minute, each beat moves %.0f mL.\n\n", rate, 1000*b.output()/rate)
	if percent > 0 {
		fmt.Fprintf(&t, "Now each measurement has an error of %g percent, and you repeat all three %d times.\n", percent, len(list))
		fmt.Fprintf(&t, "Of 100 answers, 95 lie between %.2f and %.2f litres each minute.\n", low, high)
		fmt.Fprintf(&t, "The error of the small difference is %.1f mL, or %.0f percent of it.\n", b.noise(percent), 100*b.noise(percent)/b.difference())
	}
	fmt.Fprintf(&t, "This is a teaching model with round numbers. It gives no medical advice.\n")
	return t.String()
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
