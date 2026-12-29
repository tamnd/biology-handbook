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

// Glycine with the pKa values 2.34 and 9.60 has its isoelectric point at the
// mean of the two: (2.34 + 9.60)/2 = 5.97. The search does not know this rule.
func TestGlycine(t *testing.T) {
	got, err := isoelectric(glycine)
	if err != nil {
		t.Fatal(err)
	}
	t.Logf("the isoelectric point of glycine is %.6f", got)
	if math.Abs(got-5.97) > rounding {
		t.Errorf("the isoelectric point is %g, want 5.97", got)
	}
	var b strings.Builder
	if err := run([]string{"-acids", "2.34", "-bases", "9.60"}, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(b.String(), "isoelectric point 5.97,") {
		t.Errorf("the program prints %q", b.String())
	}
}

// The same rule holds for each pair of one acid group and one base group. The
// test takes 40 values for each of the two. When the acid group has the larger
// pKa, the molecule is mostly without charge at the point, and the rule stays.
func TestMeanOfTwo(t *testing.T) {
	for i := range 40 {
		for j := range 40 {
			a, b := 0.35*float64(i), 0.35*float64(j)
			got, err := isoelectric([]group{{"a", a, false}, {"b", b, true}})
			if err != nil {
				t.Fatal(err)
			}
			// Between two far pKa values the charge is almost flat near zero,
			// so a small rounding of the charge moves the point more.
			limit := rounding * (1 + math.Pow(10, math.Abs(b-a)/2))
			if math.Abs(got-(a+b)/2) > limit {
				t.Errorf("pKa %g and %g: the point is %.12g, want %g within %.1g", a, b, got, (a+b)/2, limit)
			}
		}
	}
}

// Worked by hand: one unit above its pKa, a carboxyl group has lost its proton
// in 10 of 11 molecules. At pH 3.34 the amino group of glycine still has its
// proton in nearly all molecules. So the charge is 1 - 10/11 = 1/11 = 0.0909.
// At pH 3.34 the amino group has lost its proton in 6 of 10 million molecules.
func TestByHand(t *testing.T) {
	if got := glycine[0].withoutProton(3.34); math.Abs(got-10.0/11) > rounding {
		t.Errorf("one unit above the pKa the share is %g, want 10/11", got)
	}
	if got := charge(glycine, 3.34); math.Abs(got-1.0/11) > 1e-6 {
		t.Errorf("the charge of glycine at pH 3.34 is %g, want 1/11", got)
	}
	for letter, g := range sideChains {
		if got := g.withoutProton(g.pKa); got != 0.5 {
			t.Errorf("%c: at pH = pKa the share is %g, want 1/2", letter, got)
		}
	}
}

// The mean charge falls at each step of pH. Far below all pKa values it is the
// number of base groups, and far above them minus the number of acid groups. At
// each pH it is also the sum over all states of the molecule, each with its own
// chance: the test makes this sum for all 64 states of the default peptide.
func TestFallsBetweenTheLimits(t *testing.T) {
	for _, sequence := range []string{"DRVYIHPF", "G", "KKKK", "DEDE", aminoAcids} {
		groups, err := peptide(sequence)
		if err != nil {
			t.Fatal(err)
		}
		bases := 0
		for _, g := range groups {
			if g.base {
				bases++
			}
		}
		if got := charge(groups, -20); math.Abs(got-float64(bases)) > rounding {
			t.Errorf("%s: the charge in strong acid is %g, want %d", sequence, got, bases)
		}
		if got := charge(groups, 40); math.Abs(got-float64(bases-len(groups))) > rounding {
			t.Errorf("%s: the charge in strong base is %g, want %d", sequence, got, bases-len(groups))
		}
		for i := range 280 {
			pH := float64(i) / 20
			if charge(groups, pH+0.05) >= charge(groups, pH) {
				t.Errorf("%s: the charge does not fall at pH %g", sequence, pH)
			}
		}
	}

	groups, _ := peptide("DRVYIHPF")
	for _, pH := range []float64{1, 3.67, 7.4, 10, 13} {
		mean, total := 0.0, 0.0
		for state := range 1 << len(groups) {
			chance, q := 1.0, 0.0
			for i, g := range groups {
				lost := state>>i&1 == 1
				if lost {
					chance *= g.withoutProton(pH)
				} else {
					chance *= 1 - g.withoutProton(pH)
				}
				if g.base && !lost {
					q++
				}
				if !g.base && lost {
					q--
				}
			}
			mean, total = mean+chance*q, total+chance
		}
		if math.Abs(total-1) > rounding || math.Abs(mean-charge(groups, pH)) > rounding {
			t.Errorf("pH %g: the states give the charge %g, and the sum over groups gives %g", pH, mean, charge(groups, pH))
		}
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"curves.csv": 283, "groups.csv": 283, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-sequence", ""}, {"-sequence", "GXG"}, {"-acids", "2,x", "-bases", "9"}, {"-acids", "2.34"}, {"-ph", "15"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
