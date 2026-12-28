// Command coil draws coiled shells from three numbers, after the model of Raup
// (1966). It is the simulation of A1, Chapter 7.
//
//	go run ./A1/coil -out A1/coil/out
//
// A shell is a tube that turns around a straight axis and grows as it turns.
// The program takes a tube with a round section, cut by a plane through the
// axis. Three numbers give the shape:
//
//   - W, the expansion: every length is multiplied by W in one full turn.
//   - D, the distance from the axis: the distance of the inner margin of the
//     tube from the axis, divided by the distance of the outer margin.
//   - T, the translation: how far the centre of the tube moves along the axis
//     while it moves one unit away from the axis.
//
// The size of the shell does not matter for its shape, so the outer margin of
// the last opening is at the distance 1 from the axis.
//
// It writes shells.csv (the numbers of eight shells), centre.csv (the centre
// line and the width of the tube), section.csv (the shell cut by a plane
// through the axis) and summary.json. The shells are shapes of the model and
// not measured shells. With no -out it prints one shell in one line.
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
		fmt.Fprintln(os.Stderr, "coil:", err)
		os.Exit(1)
	}
}

// shape holds the three numbers of the model.
type shape struct{ W, D, T float64 }

// shell is a shape with a name and the number of turns to draw.
type shell struct {
	name string
	shape
	turns float64
}

// shells are shapes of the model. Their numbers were chosen for this program,
// so that each one looks like the thing in its name. None is a measurement.
var shells = []shell{
	{"flat coil", shape{2, 0.4, 0}, 5},
	{"open flat coil", shape{2, 0.7, 0}, 5},
	{"nautilus-like", shape{3, 0.05, 0}, 4},
	{"garden-snail-like", shape{2, 0.1, 1.5}, 5},
	{"tower", shape{1.25, 0.05, 6}, 12},
	{"loose corkscrew", shape{1.3, 0.6, 6}, 9},
	{"ear-shell-like", shape{20, 0.05, 0.5}, 2},
	{"clam-like", shape{10000, 0, 0.3}, 1},
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("coil", flag.ContinueOnError)
	fs.SetOutput(w)
	expansion := fs.Float64("w", 2, "the expansion W of one shell, above 1")
	distance := fs.Float64("d", 0.1, "the distance D of the tube from the axis, from 0 to below 1")
	translation := fs.Float64("t", 1.5, "the translation T along the axis, 0 or more")
	turns := fs.Int("turns", 4, "the number of full turns of the one shell")
	steps := fs.Int("steps", 36, "the number of points of centre.csv in one turn")
	out := fs.String("out", "", "the folder for the output of the eight shells; with none, the program prints one shell in one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	one := shape{*expansion, *distance, *translation}
	if err := one.check(); err != nil {
		return err
	}
	if *turns < 1 || *turns > 100 || *steps < 4 || *steps > 3600 {
		return errors.New("-turns must be from 1 to 100 and -steps from 4 to 3600")
	}
	if *out == "" {
		var ds []string
		for i := range *turns + 1 {
			ds = append(ds, num(one.at(float64(i)).distance/one.at(0).distance))
		}
		fmt.Fprintf(w, "W=%g D=%g T=%g: the distance from the axis after 0 to %d turns is %s times the first; one turn next to the other: %s\n",
			one.W, one.D, one.T, *turns, strings.Join(ds, ", "), one.contact())
		return nil
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# simulated: go run ./A1/coil -steps %d -out A1/coil/out\n", *steps)

	table := [][]string{{"shell", "w", "d", "t", "turns", "tube_radius", "height", "turns_next_to_each_other"}}
	centre := [][]string{{"shell", "turn", "angle_deg", "x", "y", "z", "distance", "inner_margin", "outer_margin", "tube_radius"}}
	section := [][]string{{"shell", "half_turns_before_the_opening", "x", "z", "tube_radius"}}
	for _, s := range shells {
		last := s.at(0)
		table = append(table, []string{s.name, num(s.W), num(s.D), num(s.T), num(s.turns), num(last.radius), num(last.z), s.contact()})
		n := int(math.Round(s.turns * float64(*steps)))
		for i := range n + 1 {
			back := float64(i-n) / float64(*steps)
			p := s.at(back)
			centre = append(centre, []string{s.name, num(s.turns + back), num(360 * back), num(p.x), num(p.y), num(p.z),
				num(p.distance), num(p.distance - p.radius), num(p.distance + p.radius), num(p.radius)})
		}
		for k := int(2 * s.turns); k >= 0; k-- {
			p := s.at(-float64(k) / 2)
			section = append(section, []string{s.name, strconv.Itoa(k), num(p.x), num(p.z), num(p.radius)})
		}
	}
	for name, rows := range map[string][][]string{"shells.csv": table, "centre.csv": centre, "section.csv": section} {
		if err := writeCSV(filepath.Join(*out, name), command, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "measured_shells": 0, "shells": len(shells), "steps_in_one_turn": *steps,
		"snail_distance_after_turns_0_to_4": distances(shape{2, 0.1, 1.5}, 4),
		"snail_turns_from_1_mm_to_16_mm":    shape{2, 0.1, 1.5}.turnsTo(16),
		"tower_turns_from_1_mm_to_16_mm":    shape{1.25, 0.05, 6}.turnsTo(16),
		"clam_turns_from_1_mm_to_16_mm":     shape{10000, 0, 0.3}.turnsTo(16),
		"flat_coil_turns_touch_below_d":     shape{2, 0, 0}.flatLimit(),
	})
}

func (s shape) check() error {
	if !(s.W > 1 && s.W <= 1e6) {
		return errors.New("W must be above 1 and at most a million")
	}
	if !(s.D >= 0 && s.D < 1) {
		return errors.New("D must be at least 0 and below 1")
	}
	if !(s.T >= 0 && s.T <= 1000) {
		return errors.New("T must be from 0 to 1000")
	}
	return nil
}

// point is a place on the centre line of the tube. The axis is the line x = y
// = 0, z is the distance from the tip along the axis, and distance is the
// distance from the axis.
type point struct{ x, y, z, distance, radius float64 }

// at is the point some turns after the last opening. A negative value is an
// earlier part of the shell.
func (s shape) at(turns float64) point {
	grown := math.Pow(s.W, turns)
	// The last opening has its inner margin at D and its outer margin at 1.
	r := (1 + s.D) / 2 * grown
	sin, cos := math.Sincos(2 * math.Pi * turns)
	return point{r * cos, r * sin, s.T * r, r, (1 - s.D) / 2 * grown}
}

// overlap says how one turn lies next to the turn before it, in a plane
// through the axis: below 0 there is a gap, and above 0 the two circles
// overlap, so the new turn covers a part of the old one. The value is a share
// of the distance between the two centres.
func (s shape) overlap() float64 {
	a, b := s.at(-1), s.at(0)
	centres := math.Hypot(b.distance-a.distance, b.z-a.z)
	return (a.radius+b.radius)/centres - 1
}

func (s shape) contact() string {
	switch x := s.overlap(); {
	case x > 1e-9:
		return "overlap"
	case x < -1e-9:
		return "gap"
	}
	return "touch"
}

// flatLimit is the D at which the turns of a flat coil touch: 1/W.
func (s shape) flatLimit() float64 { return 1 / s.W }

// turnsTo is the number of turns in which the shell grows to a multiple of its
// size.
func (s shape) turnsTo(multiple float64) float64 { return math.Log(multiple) / math.Log(s.W) }

// length is the exact length of the centre line between two turns. The line
// climbs at a constant angle, so its length is its gain in distance times a
// constant.
func (s shape) length(from, to float64) float64 {
	pitch := 2 * math.Pi / math.Log(s.W)
	return (s.at(to).distance - s.at(from).distance) * math.Sqrt(1+s.T*s.T+pitch*pitch)
}

func distances(s shape, turns int) []float64 {
	var ds []float64
	for i := range turns + 1 {
		ds = append(ds, s.at(float64(i)).distance/s.at(0).distance)
	}
	return ds
}

// num writes a number with six significant digits. A value below 1e-12 is the
// rounding of a zero.
func num(x float64) string {
	if math.Abs(x) < 1e-12 {
		x = 0
	}
	return strconv.FormatFloat(x, 'g', 6, 64)
}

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
