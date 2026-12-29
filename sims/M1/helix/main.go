// Command helix places the atoms of the backbone of a protein on a helix, one
// residue after the other. It is the simulation of M1, Chapter 4.
//
//	go run ./M1/helix -out M1/helix/out
//
// A regular helix needs two numbers: the residues in one full turn, and the
// rise, the way along the axis from one residue to the next. For the alpha
// helix they are 3.6 and 1.5 Å. So each residue is turned by 360/3.6 = 100
// degrees and moved by 1.5 Å, and one full turn climbs 3.6 times 1.5 Å = 5.4 Å,
// the pitch.
//
// The program has the places of the atoms N, CA, C, O and CB of one residue. It
// makes the others from it with the same turn and the same rise. Then it
// measures distances between atoms: the bond C to N between two residues, and
// the hydrogen bond from the O of residue i to the N of residue i + 4.
//
// The place of an atom is given by its distance from the axis, its angle and
// its height. These numbers were measured on helix G of the myoglobin of the
// sperm whale, residues 102 to 116 of the entry 1A6M of the Protein Data Bank
// (vojtechovsky1999 in refs/). README.md says how.
//
// It writes atoms.csv, distances.csv and summary.json. With no -out it prints
// one line.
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
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "helix:", err)
		os.Exit(1)
	}
}

// place is where an atom stands: its distance from the axis in Å, its angle
// from the CA atom of its residue in degrees, and its height above it in Å.
type place struct {
	atom                 string
	radius, angle, above float64
}

// residue holds the means over the 15 residues of helix G of 1A6M. The helix is
// right-handed and climbs from the amino end to the carboxyl end.
var residue = []place{
	{"N", 1.53, -26.1, -0.94},
	{"CA", 2.26, 0, 0},
	{"CB", 3.37, 15.2, -0.76},
	{"C", 1.68, 28.6, 1.03},
	{"O", 2.00, 24.4, 2.21},
}

// helix is the shape: the residues in one turn and the rise in Å.
type helix struct{ perTurn, rise float64 }

type point struct{ x, y, z float64 }

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("helix", flag.ContinueOnError)
	fs.SetOutput(w)
	perTurn := fs.Float64("perturn", 3.6, "the residues in one full turn")
	rise := fs.Float64("rise", 1.5, "the rise along the axis for each residue, in Å")
	residues := fs.Int("residues", 19, "the number of residues")
	out := fs.String("out", "", "the folder for the output; with none, the program prints one line")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*perTurn >= 2 && *perTurn <= 10) || !(*rise > 0 && *rise <= 4) {
		return errors.New("-perturn must be from 2 to 10 and -rise above 0 and at most 4")
	}
	if *residues < 5 || *residues > 1000 {
		return errors.New("-residues must be from 5 to 1000")
	}
	h := helix{*perTurn, *rise}
	next := distance(h.at("C", 0), h.at("N", 1))
	bond := distance(h.at("O", 0), h.at("N", 4))
	if *out == "" {
		fmt.Fprintf(w, "%g residues in a turn, rise %g Å: pitch %.2f Å, %.0f degrees for each residue; %d residues are %.1f Å long; O to N of the fourth residue on %.2f Å; bond C to N %.2f Å\n",
			h.perTurn, h.rise, h.pitch(), h.turn(), *residues, h.length(*residues), bond, next)
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# calculated: go run ./M1/helix -perturn %g -rise %g -residues %d -out M1/helix/out\n", h.perTurn, h.rise, *residues)
	atoms := [][]string{{"residue", "atom", "x", "y", "z", "distance_from_axis", "angle_deg"}}
	for i := range *residues {
		for _, a := range residue {
			p := h.at(a.atom, i)
			angle := math.Mod(a.angle+float64(i)*h.turn()+360, 360)
			atoms = append(atoms, []string{strconv.Itoa(i + 1), a.atom, num(p.x), num(p.y), num(p.z), num(a.radius), num(angle)})
		}
	}
	// O of one residue to N of a residue further on. The closest one is the
	// partner of the hydrogen bond.
	distances := [][]string{{"residues_further_on", "o_to_n", "ca_to_ca"}}
	for k := 1; k <= 8; k++ {
		distances = append(distances, []string{strconv.Itoa(k), num(distance(h.at("O", 0), h.at("N", k))), num(distance(h.at("CA", 0), h.at("CA", k)))})
	}
	for name, rows := range map[string][][]string{"atoms.csv": atoms, "distances.csv": distances} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"calculated": true, "residues_in_a_turn": h.perTurn, "rise": h.rise, "pitch": round(h.pitch()), "turn_deg": round(h.turn()),
		"residues": *residues, "length": round(h.length(*residues)), "hydrogen_bond_o_to_n": round(bond), "bond_c_to_n": round(next),
		"ca_to_next_ca": round(distance(h.at("CA", 0), h.at("CA", 1))), "side_chain_cb_from_axis": residue[2].radius,
	})
}

// pitch is the way along the axis in one full turn.
func (h helix) pitch() float64 { return h.perTurn * h.rise }

// turn is the angle from one residue to the next, in degrees.
func (h helix) turn() float64 { return 360 / h.perTurn }

// length is the way along the axis from the first CA to the last one.
func (h helix) length(residues int) float64 { return float64(residues-1) * h.rise }

// at is the place of an atom in residue i, where the first residue is 0. The
// axis of the helix is the z axis. The angle grows against the clock when z
// points at you, so the helix is right-handed.
func (h helix) at(atom string, i int) point {
	for _, a := range residue {
		if a.atom == atom {
			sin, cos := math.Sincos((a.angle + float64(i)*h.turn()) * math.Pi / 180)
			return point{a.radius * cos, a.radius * sin, a.above + float64(i)*h.rise}
		}
	}
	panic("helix: no atom " + atom)
}

func distance(a, b point) float64 { return math.Hypot(math.Hypot(a.x-b.x, a.y-b.y), a.z-b.z) }

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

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
