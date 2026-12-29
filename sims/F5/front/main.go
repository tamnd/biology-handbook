// Command front lets a species spread along a coast: the animals wander and
// have young. How fast does the edge of the range move? It is the simulation of
// F5, Chapter 13.
//
//	go run ./F5/front -out F5/front/out
//
// The density u is a share of the limit K. It follows the equation of Fisher and
// of Kolmogorov and co-workers (1937):
//
//	du/dt = D d2u/dx2 + r u (1 - u)
//
// The program solves it on a line of boxes with lib/grid. The front is the place
// where the density is half of the limit. Its speed comes close to
// 2 sqrt(r D). It does so from below and slowly: at the time t the speed is
// about 2 sqrt(r D) (1 - 3/(4 r t)). This holds for a start with an edge, with
// no animals beyond some place.
//
// The numbers are made up and belong to no species. Lengths are in kilometres
// and times in years. There is no chance in the model, so there is no seed.
//
// It writes profiles.csv (the density along the coast at the start and at five
// times), speed.csv (the place and the speed of the front in time) and
// summary.json. With no -out it prints one line.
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

	"github.com/tamnd/biology-handbook/sims/lib/grid"
	"github.com/tamnd/biology-handbook/sims/lib/kinetics"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "front:", err)
		os.Exit(1)
	}
}

// species holds the growth for each year and the diffusion coefficient in
// square kilometres for each year.
type species struct{ r, d float64 }

const (
	looks    = 50 // the front is measured this many times
	pictures = 5  // the profiles after the start
)

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("front", flag.ContinueOnError)
	fs.SetOutput(w)
	r := fs.Float64("r", 1, "the growth for each head when there are few, for each year")
	d := fs.Float64("d", 25, "the diffusion coefficient, in square kilometres for each year")
	years := fs.Float64("years", 50, "the time to follow")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	for _, x := range []float64{*r, *d, *years} {
		if !(x >= 1e-6 && x <= 1e6) {
			return errors.New("-r, -d and -years must be from 1e-6 to 1e6")
		}
	}
	if x := *r * *years; !(x >= 5 && x <= 200) {
		return errors.New("-r times -years must be from 5 to 200: a shorter run has no front, and a longer one takes minutes")
	}
	s := species{*r, *d}
	places, profiles, box := s.spread(*years, 0.25, looks)
	each := *years / looks
	speed := func(i int) float64 { return (places[i] - places[i-1]) / each }
	last := speed(looks)
	if *out == "" {
		fmt.Fprintf(w, "after %g years the front is at %.4g km and moves at %.4g km each year; 2 sqrt(rD) is %.4g, and the slow approach predicts %.4g\n",
			*years, places[looks], last, s.limit(), s.approach(*years-each/2))
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./F5/front -r %g -d %g -years %g -out F5/front/out\n", s.r, s.d, *years)
	table := [][]string{{"km"}}
	for i := range pictures + 1 {
		table[0] = append(table[0], "year_"+num(*years*float64(i)/pictures))
	}
	for x := range profiles[0] {
		km := (float64(x) + 0.5) * box
		if km > places[looks]+10*s.width() {
			break
		}
		row := []string{num(km)}
		for i := range pictures + 1 {
			u := profiles[i*looks/pictures][x]
			if u < 1e-9 {
				u = 0
			}
			row = append(row, num(u))
		}
		table = append(table, row)
	}
	speeds := [][]string{{"years", "front_km", "middle_of_the_interval", "speed", "speed_by_the_slow_approach", "limit"}}
	for i := 1; i <= looks; i++ {
		middle := (float64(i) - 0.5) * each
		approach := ""
		if s.r*middle >= 4 { // the formula is for later times
			approach = num(s.approach(middle))
		}
		speeds = append(speeds, []string{num(float64(i) * each), num(places[i]), num(middle), num(speed(i)), approach, num(s.limit())})
	}
	for name, rows := range map[string][][]string{"profiles.csv": table, "speed.csv": speeds} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	at := looks / 5
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "r": s.r, "d": s.d, "years": *years, "box_km": round(box),
		"limit_of_the_speed": round(s.limit()), "speed_after_one_fifth_of_the_time": round(speed(at)), "speed_at_the_end": round(last),
		"share_of_the_limit_at_the_end": round(last / s.limit()), "front_km_at_the_end": round(places[looks]), "speed_by_the_slow_approach_at_the_end": round(s.approach(*years - each/2)),
	})
}

// limit is the speed that the front comes close to.
func (s species) limit() float64 { return 2 * math.Sqrt(s.r*s.d) }

// width is the length sqrt(D/r). The front is a few of these wide.
func (s species) width() float64 { return math.Sqrt(s.d / s.r) }

// approach is the speed at a later time t. The front falls back behind the limit
// by 3/2 ln(r t) widths (Bramson 1983, DOI 10.1090/memo/0285), and this is the
// speed that belongs to it. Smaller terms are left out.
func (s species) approach(t float64) float64 {
	return s.limit() * (1 - 3/(4*s.r*t))
}

// spread starts with a full population in the first widths of the coast and
// none beyond. It gives the place of the front and the density in each box, at
// the start and at the given number of looks at equal distances in time. The
// boxes have the length share times the width, with the length in kilometres as
// the last result.
//
// The step is one twelfth of the longest stable step. The boxes make the front a
// little too fast and the steps make it a little too slow, and with this step
// the two errors cancel in the first order.
func (s species) spread(years, share float64, looks int) ([]float64, [][]float64, float64) {
	box := share * s.width()
	// Beyond the front the animals are few, but they set the speed. The coast
	// leaves room for them, wider for a longer time.
	room := 15*s.width() + 6*math.Sqrt(s.d*years)
	g := grid.Grid{NX: int(math.Ceil((s.limit()*years + room) / box)), NY: 1, H: box}
	u := make([]float64, g.NX)
	for x := range int(math.Round(1 / share)) {
		u[x] = 1
	}
	steps := int(math.Ceil(years / float64(looks) / (g.MaxStep(s.d) / 12)))
	dt := years / float64(looks*steps)
	places, profiles := []float64{place(u, box)}, [][]float64{u}
	for range looks {
		for range steps {
			old := u
			u = g.Step(old, s.d, dt, func(i int) float64 { return kinetics.Logistic(old[i], s.r, 1) })
		}
		places, profiles = append(places, place(u, box)), append(profiles, u)
	}
	return places, profiles, box
}

// place is where the density falls below one half. Between the middles of two
// boxes the program takes a straight line for ln(u/(1 - u)), which is almost
// straight in a front.
func place(u []float64, box float64) float64 {
	line := func(u float64) float64 { return max(-50, min(50, math.Log(u/(1-u)))) }
	for x := len(u) - 2; x >= 0; x-- {
		if u[x] >= 0.5 {
			return box * (float64(x) + 0.5 + line(u[x])/(line(u[x])-line(u[x+1])))
		}
	}
	return 0
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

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
