package main

import (
	"math"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The model has no chance in it, so each test makes one run for each case. A
// result may be off by the rounding of a few steps, 1e-12.
const rounding = 1e-12

var alpha = helix{3.6, 1.5}

// 3.6 residues of 1.5 Å give a pitch of 5.4 Å. The test does not trust the
// formula only. It follows the CA atoms, adds up the angle that they turn and
// the height that they climb, and divides the height by the number of turns.
func TestPitch(t *testing.T) {
	if got := alpha.pitch(); math.Abs(got-5.4) > rounding {
		t.Errorf("the pitch is %g, want 5.4", got)
	}
	for _, h := range []helix{alpha, {3, 2}, {4.4, 1.15}, {3.7, 1.47}} {
		turned, climbed := 0.0, 0.0
		for i := range 100 {
			a, b := h.at("CA", i), h.at("CA", i+1)
			turned += math.Atan2(a.x*b.y-a.y*b.x, a.x*b.x+a.y*b.y)
			climbed += b.z - a.z
		}
		got := climbed / (turned / (2 * math.Pi))
		t.Logf("%g residues of %g Å: pitch %.4f Å from the atoms", h.perTurn, h.rise, got)
		if math.Abs(got-h.perTurn*h.rise) > 1e-9 {
			t.Errorf("%g residues of %g Å: the atoms give the pitch %g, want %g", h.perTurn, h.rise, got, h.perTurn*h.rise)
		}
	}
}

// Worked by hand: 18 residues further on is 18/3.6 = 5 full turns and
// 18 times 1.5 Å = 27 Å. So the atom stands exactly above the first one, 27 Å
// higher.
func TestEighteenResidues(t *testing.T) {
	for _, a := range residue {
		first, last := alpha.at(a.atom, 0), alpha.at(a.atom, 18)
		if math.Abs(last.x-first.x) > rounding || math.Abs(last.y-first.y) > rounding || math.Abs(last.z-first.z-27) > rounding {
			t.Errorf("%s: residue 18 further on is at %v, and the first is at %v", a.atom, last, first)
		}
	}
}

// The atoms were measured on one helix, and the turn and the rise come from the
// book. The two must fit together, so the test compares distances that were not
// put in. The wanted values are the means of the same distances in helix G of
// 1A6M. The limits are 0.05 Å for a bond and 0.1 Å for the longer distances.
func TestDistances(t *testing.T) {
	for _, c := range []struct {
		name         string
		a, b         point
		want, within float64
	}{
		{"N to CA", alpha.at("N", 0), alpha.at("CA", 0), 1.46, 0.05},
		{"CA to C", alpha.at("CA", 0), alpha.at("C", 0), 1.53, 0.05},
		{"C to O", alpha.at("C", 0), alpha.at("O", 0), 1.23, 0.05},
		{"CA to CB", alpha.at("CA", 0), alpha.at("CB", 0), 1.53, 0.05},
		{"C to N of the next residue", alpha.at("C", 0), alpha.at("N", 1), 1.34, 0.05},
		{"CA to the next CA", alpha.at("CA", 0), alpha.at("CA", 1), 3.80, 0.1},
		{"O to N four residues on", alpha.at("O", 0), alpha.at("N", 4), 2.98, 0.1},
	} {
		got := distance(c.a, c.b)
		t.Logf("%s: %.3f Å, measured %.2f Å", c.name, got, c.want)
		if math.Abs(got-c.want) > c.within {
			t.Errorf("%s: %.3f Å, want %.2f within %g", c.name, got, c.want, c.within)
		}
	}
}

// The partner of the hydrogen bond is the residue i + 4: its N is closer to the
// O of residue i than any other N further on.
func TestPartner(t *testing.T) {
	best, partner := math.Inf(1), 0
	for k := 2; k < 30; k++ {
		if d := distance(alpha.at("O", 0), alpha.at("N", k)); d < best {
			best, partner = d, k
		}
	}
	if partner != 4 {
		t.Errorf("the closest N is %d residues on, want 4", partner)
	}
}

// The amino acids are L amino acids. Look at CA with the hydrogen in front: CO,
// the side chain R and N then follow each other with the clock (the word CORN).
// The hydrogen points away from the sum of the other three bonds.
func TestLAminoAcids(t *testing.T) {
	ca := alpha.at("CA", 0)
	arrow := func(atom string) point {
		p := alpha.at(atom, 0)
		return point{p.x - ca.x, p.y - ca.y, p.z - ca.z}
	}
	co, r, n := arrow("C"), arrow("CB"), arrow("N")
	// Seen from the hydrogen, with the clock means that the triple product
	// (CO x R) . N is positive when the hydrogen points towards the viewer.
	triple := (co.y*r.z-co.z*r.y)*n.x + (co.z*r.x-co.x*r.z)*n.y + (co.x*r.y-co.y*r.x)*n.z
	if triple <= 0 {
		t.Errorf("the triple product is %g: these are D amino acids", triple)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"atoms.csv": 2 + 19*5, "distances.csv": 10, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-perturn", "1"}, {"-perturn", "NaN"}, {"-rise", "0"}, {"-residues", "4"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
