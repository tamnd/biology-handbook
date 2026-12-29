// Command spin follows particles of three sizes in a turning tube, from the
// first second to the pellet. It is the simulation of F7, Chapter 5.
//
//	go run ./F7/spin -out F7/spin/out
//
// A point at the distance r from the axis of a rotor that turns with the
// angular speed w needs the acceleration w*w*r to stay on its circle. This
// number divided by the gravity of the Earth is the relative force. A small
// ball in a liquid soon moves outward at the speed at which the friction
// balances the push. By the law of Stokes this speed is
//
//	dr/dt = s w w r, with s = d d (ball density - liquid density) / (18 viscosity)
//
// and d the diameter. The program solves this equation with the package
// lib/ode. At the start the particles are spread evenly through the liquid.
// It asks for each moment: where did the particle start that reaches the bottom
// now? All that started farther out are in the pellet already.
//
// The sizes, densities and the viscosity are round numbers made up for
// teaching. There is no chance in the model.
//
// It prints a table and, with -out, writes course.csv (the share of each size in
// the pellet against time, at one speed and at twice the speed) and
// summary.json.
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

	"github.com/tamnd/biology-handbook/sims/lib/ode"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "spin:", err)
		os.Exit(1)
	}
}

const gravity = 9.80665 // metres per second squared

// particle is one kind of ball.
type particle struct {
	name     string
	diameter float64 // in micrometres
}

var particles = []particle{{"large", 5}, {"middle", 1}, {"small", 0.1}}

// liquid holds what the liquid and the balls have in common.
type liquid struct {
	heavier   float64 // the density of a ball minus that of the liquid, in kg per cubic metre
	viscosity float64 // in millipascal seconds; water at 20 degrees has 1
}

// tube holds the place of the liquid in the rotor and the speed.
type tube struct {
	radius float64 // from the axis to the middle of the liquid, in cm
	depth  float64 // of the liquid, from its surface to the bottom, in cm
	rpm    float64 // turns per minute
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("spin", flag.ContinueOnError)
	fs.SetOutput(w)
	radius := fs.Float64("radius", 8, "the distance from the axis to the middle of the liquid, in cm")
	depth := fs.Float64("depth", 2, "the way through the liquid from its surface to the bottom of the tube, in cm")
	rpm := fs.Float64("rpm", 3000, "the speed, in turns per minute")
	minutes := fs.Float64("minutes", 10, "the time of the table, in minutes")
	heavier := fs.Float64("heavier", 70, "the density of a particle minus that of the liquid, in kg per cubic metre")
	viscosity := fs.Float64("viscosity", 2, "the viscosity of the liquid, in mPa s (water at 20 °C has 1)")
	out := fs.String("out", "", "the folder for the output files; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*radius >= 1 && *radius <= 100 && *depth > 0 && *depth <= *radius) {
		return errors.New("-radius must be from 1 to 100, and -depth above 0 and at most -radius")
	}
	if !(*rpm >= 1 && *rpm <= 100000 && *minutes > 0 && *minutes <= 1e6) {
		return errors.New("-rpm must be from 1 to 100000, and -minutes above 0 and at most 1e6")
	}
	if !(*heavier >= 1 && *heavier <= 20000 && *viscosity >= 0.1 && *viscosity <= 1e4) {
		return errors.New("-heavier must be from 1 to 20000 and -viscosity from 0.1 to 10000")
	}
	l := liquid{*heavier, *viscosity}
	slow := tube{*radius, *depth, *rpm}
	fast := slow
	fast.rpm *= 2

	report(w, l, slow, fast, *minutes)
	if *out == "" {
		return nil
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./F7/spin -radius %g -depth %g -rpm %g -minutes %g -heavier %g -viscosity %g -out F7/spin/out\n",
		*radius, *depth, *rpm, *minutes, *heavier, *viscosity)
	if err := writeCSV(filepath.Join(*out, "course.csv"), comment, course(l, slow, fast)); err != nil {
		return err
	}
	return writeJSON(filepath.Join(*out, "summary.json"), summary(l, slow, fast, *minutes))
}

// force is the relative force at the distance r cm from the axis: how many
// times the gravity of the Earth.
func (t tube) force(r float64) float64 {
	w := t.angular()
	return w * w * r / 100 / gravity
}

// angular is the angular speed in radians per second.
func (t tube) angular() float64 { return 2 * math.Pi * t.rpm / 60 }

func (t tube) surface() float64 { return t.radius - t.depth/2 }
func (t tube) bottom() float64  { return t.radius + t.depth/2 }

// coefficient is the sedimentation coefficient s of a ball in seconds: its
// speed divided by the acceleration.
func (l liquid) coefficient(p particle) float64 {
	d := p.diameter * 1e-6
	return d * d * l.heavier / (18 * l.viscosity * 1e-3)
}

// rate is s w w, for each second. A particle at the distance r moves outward
// at rate times r.
func rate(l liquid, t tube, p particle) float64 {
	return l.coefficient(p) * t.angular() * t.angular()
}

// startOf gives the distance from the axis, in cm, at which a particle started
// that reaches the bottom after some seconds. The program follows it back from
// the bottom.
func startOf(rate float64, t tube, seconds float64) float64 {
	back := func(_ float64, r []float64) []float64 { return []float64{-rate * r[0]} }
	steps := 20 + int(20*rate*seconds)
	path := ode.Solve(back, 0, []float64{t.bottom()}, seconds, steps)
	return path[len(path)-1].Y[0]
}

// pellet is the share of the particles that lie at the bottom after some
// seconds.
func pellet(rate float64, t tube, seconds float64) float64 {
	// A particle from the surface moves at rate times surface or faster. When
	// this speed carries it to the bottom, all particles are down.
	if rate*t.surface()*seconds >= t.depth {
		return 1
	}
	return math.Min(1, (t.bottom()-startOf(rate, t, seconds))/t.depth)
}

// clearing is the time in seconds after which the last particle, the one from
// the surface, is down. It is the exact solution of the equation.
func clearing(rate float64, t tube) float64 {
	return math.Log(t.bottom()/t.surface()) / rate
}

func report(w io.Writer, l liquid, slow, fast tube, minutes float64) {
	fmt.Fprintf(w, "The liquid is from %g to %g cm from the axis.\n", slow.surface(), slow.bottom())
	for _, t := range []tube{slow, fast} {
		fmt.Fprintf(w, "%6g turns per minute: %.0f times gravity in the middle, %.0f at the surface, %.0f at the bottom\n",
			t.rpm, t.force(t.radius), t.force(t.surface()), t.force(t.bottom()))
	}
	fmt.Fprintf(w, "\nShare in the pellet after %g minutes, and the time until all are down:\n", minutes)
	fmt.Fprintf(w, "%-8s %9s   %18s   %18s\n", "particle", "diameter", per(slow), per(fast))
	for _, p := range particles {
		a, b := rate(l, slow, p), rate(l, fast, p)
		fmt.Fprintf(w, "%-8s %6g µm   %6.1f %% %9s   %6.1f %% %9s\n", p.name, p.diameter,
			100*pellet(a, slow, 60*minutes), clock(clearing(a, slow)),
			100*pellet(b, fast, 60*minutes), clock(clearing(b, fast)))
	}
}

func per(t tube) string { return fmt.Sprintf("%g per minute", t.rpm) }

// clock writes a time in the unit that fits.
func clock(seconds float64) string {
	switch {
	case seconds < 100:
		return fmt.Sprintf("%.3g s", seconds)
	case seconds < 6000:
		return fmt.Sprintf("%.3g min", seconds/60)
	}
	return fmt.Sprintf("%.3g h", seconds/3600)
}

// course has the shares at 121 times from one second to the moment when the
// last particle is down at the lower speed. The times grow by the same factor
// each time.
func course(l liquid, slow, fast tube) [][]string {
	header := []string{"minutes"}
	end := 1.0
	for _, t := range []tube{slow, fast} {
		for _, p := range particles {
			header = append(header, fmt.Sprintf("%s_%g", p.name, t.rpm))
			end = math.Max(end, clearing(rate(l, t, p), t))
		}
	}
	rows := [][]string{header}
	for i := 0; i <= 120; i++ {
		seconds := math.Pow(end, float64(i)/120)
		row := []string{num(seconds / 60)}
		for _, t := range []tube{slow, fast} {
			for _, p := range particles {
				row = append(row, num(pellet(rate(l, t, p), t, seconds)))
			}
		}
		rows = append(rows, row)
	}
	return rows
}

func summary(l liquid, slow, fast tube, minutes float64) map[string]any {
	speeds := []any{}
	for _, t := range []tube{slow, fast} {
		kinds := []any{}
		for _, p := range particles {
			k := rate(l, t, p)
			kinds = append(kinds, map[string]any{
				"name": p.name, "diameter_um": p.diameter, "coefficient_svedberg": round(l.coefficient(p) * 1e13),
				"share_in_the_pellet": round(pellet(k, t, 60*minutes)), "minutes_until_all_are_down": round(clearing(k, t) / 60),
			})
		}
		speeds = append(speeds, map[string]any{
			"rpm": t.rpm, "relative_force_middle": round(t.force(t.radius)), "relative_force_surface": round(t.force(t.surface())),
			"relative_force_bottom": round(t.force(t.bottom())), "particles": kinds,
		})
	}
	return map[string]any{"simulated": true, "made_up_numbers": true, "minutes": minutes, "speeds": speeds}
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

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
