// Command airlung calculates the pressure of oxygen in the alveoli from the
// pressure of the air and the carbon dioxide of the body. It is the simulation
// of A2, Chapter 12.
//
//	go run ./A2/airlung -out A2/airlung/out
//
// Dry air pushes with the pressure P, and the share F of it is oxygen. On the
// way in the air takes up water vapour of 47 mmHg, the vapour pressure of water
// at 37 °C. In the alveoli the blood takes oxygen away and brings carbon
// dioxide. The quotient R is the carbon dioxide that comes for each oxygen that
// goes. This gives the short rule of the textbooks:
//
//	alveolar oxygen = F (P - 47) - CO2/R
//
// When R is below 1, less gas comes than goes, so the nitrogen that stays is
// squeezed a little. The full rule counts this:
//
//	alveolar oxygen = F (P - 47) - CO2 (F + (1 - F)/R)
//
// The pressure at a height is from an equation of West (1996) for high places
// within about 30 degrees of the equator. There is no chance in the model, so
// there is no seed. This is a teaching model, no medical instrument, and it
// gives no advice.
//
// It writes heights.csv (oxygen from sea level to 9,000 m, for four pressures
// of carbon dioxide), carbon.csv (alveolar oxygen against carbon dioxide),
// result.txt (the text that it prints) and summary.json. With no -out it only
// prints the text. All pressures are in mmHg.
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
		fmt.Fprintln(os.Stderr, "airlung:", err)
		os.Exit(1)
	}
}

// vapour is the pressure of water vapour in air that is warm and wet, in mmHg.
const vapour = 47

// kilopascal is 1 mmHg in kPa.
const kilopascal = 0.133322

// air holds the pressure in mmHg, the share of oxygen in dry air, the carbon
// dioxide in the alveoli in mmHg, and the quotient.
type air struct{ pressure, oxygen, carbon, quotient float64 }

// carbons are the pressures of carbon dioxide in heights.csv.
var carbons = []float64{40, 30, 20, 10}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("airlung", flag.ContinueOnError)
	fs.SetOutput(w)
	pressure := fs.Float64("pressure", 760, "the pressure of the air, in mmHg")
	height := fs.Float64("height", 0, "the height above the sea in metres; the program then works out the pressure")
	percent := fs.Float64("oxygen", 21, "the oxygen in dry air, in percent")
	carbon := fs.Float64("co2", 40, "the carbon dioxide in the alveoli, in mmHg")
	quotient := fs.Float64("quotient", 0.8, "the carbon dioxide given off for each oxygen taken up")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	given := map[string]bool{}
	fs.Visit(func(f *flag.Flag) { given[f.Name] = true })
	if given["height"] {
		if given["pressure"] {
			return errors.New("give -height or -pressure, and not both")
		}
		if !(*height >= 0 && *height <= 9000) {
			return errors.New("-height must be from 0 to 9000 metres")
		}
		*pressure = pressureAt(*height)
	}
	if !(*pressure >= 100 && *pressure <= 5000) {
		return errors.New("-pressure must be from 100 to 5000 mmHg")
	}
	if !(*percent > 0 && *percent <= 100 && *carbon >= 0 && *carbon <= 150 && *quotient >= 0.6 && *quotient <= 1.3) {
		return errors.New("-oxygen must be above 0 and at most 100, -co2 from 0 to 150, and -quotient from 0.6 to 1.3")
	}
	a := air{*pressure, *percent / 100, *carbon, *quotient}
	text := a.report()
	fmt.Fprint(w, text)
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# calculated from a model, pressures in mmHg: go run ./A2/airlung -pressure %g -oxygen %g -co2 %g -quotient %g -out A2/airlung/out\n",
		a.pressure, *percent, a.carbon, a.quotient)
	heights := [][]string{{"height_m", "air", "oxygen_dry_air", "oxygen_windpipe"}}
	for _, c := range carbons {
		heights[0] = append(heights[0], "oxygen_alveoli_co2_"+num(c))
	}
	for h := 0.0; h <= 9000; h += 100 {
		one := air{pressureAt(h), a.oxygen, 0, a.quotient}
		row := []string{num(h), num(one.pressure), num(one.dry()), num(one.windpipe())}
		for _, c := range carbons {
			one.carbon = c
			row = append(row, possible(one.alveoli()))
		}
		heights = append(heights, row)
	}
	table := [][]string{{"co2", "oxygen_alveoli", "oxygen_alveoli_full_rule"}}
	for c := 5.0; c <= 80; c++ {
		one := air{a.pressure, a.oxygen, c, a.quotient}
		table = append(table, []string{num(c), possible(one.alveoli()), possible(one.full())})
	}
	for name, rows := range map[string][][]string{"heights.csv": heights, "carbon.csv": table} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	if err := os.WriteFile(filepath.Join(*out, "result.txt"), []byte(text), 0o644); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"calculated": true, "unit": "mmHg", "pressure": round(a.pressure), "oxygen_share": a.oxygen, "co2": a.carbon, "quotient": a.quotient,
		"oxygen_dry_air": round(a.dry()), "oxygen_windpipe": round(a.windpipe()),
		"oxygen_alveoli": round(a.alveoli()), "oxygen_alveoli_full_rule": round(a.full()),
	})
}

// dry is the pressure of oxygen in dry air.
func (a air) dry() float64 { return a.oxygen * a.pressure }

// windpipe is the pressure of oxygen when the air is warm and wet.
func (a air) windpipe() float64 { return a.oxygen * (a.pressure - vapour) }

// alveoli is the pressure of oxygen in the alveoli after the short rule.
func (a air) alveoli() float64 { return a.windpipe() - a.carbon/a.quotient }

// full is the same with the nitrogen counted.
func (a air) full() float64 {
	return a.windpipe() - a.carbon*(a.oxygen+(1-a.oxygen)/a.quotient)
}

// pressureAt is the pressure of the air at a height in metres, after West
// (1996). At sea level it gives 759.5 mmHg.
func pressureAt(metres float64) float64 {
	h := metres / 1000
	return math.Exp(6.63268 - 0.1112*h - 0.00149*h*h)
}

// possible leaves the place empty when the rule gives no pressure above zero.
func possible(x float64) string {
	if x <= 0 {
		return ""
	}
	return num(x)
}

// report is the text for the reader.
func (a air) report() string {
	var b strings.Builder
	line := func(where string, x float64) {
		fmt.Fprintf(&b, "%-44s%6.1f mmHg%7.1f kPa\n", where, x, x*kilopascal)
	}
	fmt.Fprintf(&b, "Air of %.1f mmHg with %g percent oxygen. Carbon dioxide in the alveoli: %g mmHg.\n", a.pressure, 100*a.oxygen, a.carbon)
	fmt.Fprintf(&b, "The body gives off %g carbon dioxide for each oxygen.\n\n", a.quotient)
	fmt.Fprintf(&b, "Pressure of oxygen on the way in\n")
	line("  in dry air", a.dry())
	line("  in the windpipe, warm and wet", a.windpipe())
	if a.alveoli() > 0 {
		line("  in the alveoli", a.alveoli())
		line("  in the alveoli, with the nitrogen counted", a.full())
		fmt.Fprintf(&b, "\nCheck: %.1f - %g / %g = %.1f mmHg.\n", a.windpipe(), a.carbon, a.quotient, a.alveoli())
	} else {
		fmt.Fprintf(&b, "\nThe rule gives %.1f mmHg for the alveoli, and no pressure is below zero.\n", a.alveoli())
		fmt.Fprintf(&b, "So nobody can live in this air with so much carbon dioxide in the alveoli.\n")
		fmt.Fprintf(&b, "A climber breathes far more, and that washes carbon dioxide out. Try a smaller -co2.\n")
	}
	fmt.Fprintf(&b, "This is a teaching model. It gives no medical advice.\n")
	return b.String()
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
