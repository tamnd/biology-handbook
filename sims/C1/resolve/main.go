// Command resolve shows why two points of light closer than about 0.2
// micrometres merge into one under a light microscope, and why more
// magnification does not pull them apart. It is the simulation of C1, Chapter 1.
//
//	go run ./C1/resolve -out C1/resolve/out
//
// It writes profile.csv (the brightness across the image of two points at a
// chosen separation), limit.csv (the merge separation against the Abbe distance
// for a range of wavelengths and apertures) and summary.json. With no -out it
// prints the merge separation for the chosen settings.
package main

import (
	"encoding/csv"
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"strconv"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "resolve:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("resolve", flag.ContinueOnError)
	fs.SetOutput(w)
	lambda := fs.Float64("lambda", 550, "the wavelength of the light, in nanometres")
	na := fs.Float64("na", 1.4, "the numerical aperture of the objective")
	sep := fs.Float64("sep", 0, "the separation of the two points for profile.csv, in nanometres (0 means the merge separation)")
	mag := fs.Float64("mag", 1, "the magnification, which is cosmetic and cannot change what is resolved")
	out := fs.String("out", "", "the output folder (empty prints a one line summary)")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *lambda <= 0 || *na <= 0 {
		return fmt.Errorf("lambda and na must be positive")
	}

	s := sparrow(*lambda, *na)
	d := abbe(*lambda, *na)
	if *sep <= 0 {
		*sep = s
	}

	if *out == "" {
		fmt.Fprintf(w, "lambda = %.0f nm, NA = %.2f: Abbe d = %.1f nm, points merge at %.1f nm (%.2f of d). Magnification %.0f does not change this.\n",
			*lambda, *na, d, s, s/d, *mag)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	if err := writeProfile(filepath.Join(*out, "profile.csv"), *sep, *lambda, *na); err != nil {
		return err
	}
	if err := writeLimit(filepath.Join(*out, "limit.csv")); err != nil {
		return err
	}
	return writeSummary(filepath.Join(*out, "summary.json"), *lambda, *na, *mag)
}

// writeProfile writes the brightness across the image of two points at the
// separation sep: the point x in nanometres, the total brightness, and the
// share from each of the two discs. The brightness is a fraction of the peak of
// one disc.
func writeProfile(path string, sep, lambda, na float64) error {
	f, err := os.Create(path)
	if err != nil {
		return err
	}
	defer f.Close()
	c := csv.NewWriter(f)
	defer c.Flush()
	if err := c.Write([]string{"x_nm", "total", "left", "right"}); err != nil {
		return err
	}
	span := abbe(lambda, na) * 4
	const steps = 400
	for i := 0; i <= steps; i++ {
		x := -span + 2*span*float64(i)/steps
		l := airy(x+sep/2, lambda, na)
		r := airy(x-sep/2, lambda, na)
		row := []string{
			strconv.FormatFloat(x, 'f', 3, 64),
			strconv.FormatFloat(l+r, 'f', 6, 64),
			strconv.FormatFloat(l, 'f', 6, 64),
			strconv.FormatFloat(r, 'f', 6, 64),
		}
		if err := c.Write(row); err != nil {
			return err
		}
	}
	return nil
}

// writeLimit writes, for a range of wavelengths and apertures, the Abbe
// distance d = lambda / (2 na), the separation at which the two points merge,
// and the ratio of the two. The ratio stays near one, which is the point: the
// merge happens near the Abbe distance whatever the settings.
func writeLimit(path string) error {
	f, err := os.Create(path)
	if err != nil {
		return err
	}
	defer f.Close()
	c := csv.NewWriter(f)
	defer c.Flush()
	if err := c.Write([]string{"lambda_nm", "na", "abbe_nm", "merge_nm", "merge_over_abbe"}); err != nil {
		return err
	}
	for _, lambda := range []float64{400, 450, 500, 550, 600, 650, 700} {
		for _, na := range []float64{0.25, 0.65, 1.4} {
			d := abbe(lambda, na)
			s := sparrow(lambda, na)
			row := []string{
				strconv.FormatFloat(lambda, 'f', 0, 64),
				strconv.FormatFloat(na, 'f', 2, 64),
				strconv.FormatFloat(d, 'f', 1, 64),
				strconv.FormatFloat(s, 'f', 1, 64),
				strconv.FormatFloat(s/d, 'f', 4, 64),
			}
			if err := c.Write(row); err != nil {
				return err
			}
		}
	}
	return nil
}

// writeSummary writes the green light case of the text and the check that
// magnification does not help.
func writeSummary(path string, lambda, na, mag float64) error {
	d := abbe(lambda, na)
	s := sparrow(lambda, na)
	sum := map[string]any{
		"lambda_nm":          lambda,
		"na":                 na,
		"abbe_nm":            d,
		"merge_nm":           s,
		"merge_over_abbe":    s / d,
		"mag":                mag,
		"resolved_at_merge":  resolved(s, lambda, na, 1),
		"mag_changes_result": resolved(s*0.98, lambda, na, 1) != resolved(s*0.98, lambda, na, mag),
	}
	b, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, append(b, '\n'), 0o644)
}
