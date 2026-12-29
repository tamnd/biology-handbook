package main

import (
	"math"
	"math/big"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func balanced(t *testing.T, formula string) (molecule, numbers) {
	t.Helper()
	m, err := parse(formula)
	if err != nil {
		t.Fatal(err)
	}
	n, err := burn(m)
	if err != nil {
		t.Fatal(err)
	}
	if left, right := n.atoms(m); left != right {
		t.Errorf("%s: %v before and %v after", formula, left, right)
	}
	return m, n
}

// Equations that are known from other books: the fat of Meerman and Brown,
// tristearin (which needs two molecules, because 163 is odd), triolein, the
// palmitic acid of the chapter, and glucose.
func TestKnownEquations(t *testing.T) {
	for formula, want := range map[string]numbers{
		"C55H104O6": {1, 78, 55, 52},
		"C57H110O6": {2, 163, 114, 110},
		"C57H104O6": {1, 80, 57, 52},
		"C16H32O2":  {1, 23, 16, 16},
		"C6H12O6":   {1, 6, 6, 6},
	} {
		if _, n := balanced(t, formula); n != want {
			t.Errorf("%s: %v, want %v", formula, n, want)
		}
	}
}

// The atoms agree for each fat with three straight chains of 12 to 22 carbons
// and up to 6 double bonds, and the equation has the smallest whole numbers.
func TestManyFats(t *testing.T) {
	for chains := int64(36); chains <= 66; chains++ {
		for double := int64(0); double <= 6; double++ {
			// Glycerol has 3 carbons. A fat with no double bond in its chains has
			// 2n - 4 hydrogens for n carbons.
			c := chains + 3
			m := molecule{c, 2*c - 4 - 2*double, 6}
			n, err := burn(m)
			if err != nil {
				t.Fatal(err)
			}
			if left, right := n.atoms(m); left != right {
				t.Errorf("%v: %v before and %v after", m, left, right)
			}
			if gcd(gcd(n.fat, n.o2), gcd(n.co2, n.h2o)) != 1 {
				t.Errorf("%v: the numbers %v have a common divisor", m, n)
			}
		}
	}
}

// 10 kg of fat take 29 kg of oxygen and give 28 kg of carbon dioxide and 11 kg
// of water, to the nearest kilogram (Meerman and Brown 2014). What goes in comes
// out: the masses are equal as whole numbers, with nothing rounded.
func TestTenKilograms(t *testing.T) {
	fat, n := balanced(t, "C55H104O6")
	in, out := n.fat*fat.weight()+n.o2*oxygen.weight(), n.co2*carbonDioxide.weight()+n.h2o*water.weight()
	if in != out {
		t.Errorf("%d goes in and %d comes out", in, out)
	}
	for what, x := range map[string][2]int64{
		"oxygen": {n.o2 * oxygen.weight(), 29}, "carbon dioxide": {n.co2 * carbonDioxide.weight(), 28}, "water": {n.h2o * water.weight(), 11},
	} {
		kg := 10 * float64(x[0]) / float64(fat.weight())
		t.Logf("%s: %.3f kg", what, kg)
		if math.Round(kg) != float64(x[1]) {
			t.Errorf("%s: %.3f kg, want %d", what, kg, x[1])
		}
	}
}

// The paper adds 55 carbon and 4 oxygen atoms, 661 + 64 of 861 daltons, and
// finds 84 percent. The rest, 105 + 32 daltons, is 16 percent.
func TestEightyFourPercent(t *testing.T) {
	fat, n := balanced(t, "C55H104O6")
	got, _ := hundred(shareInCO2(fat, big.NewRat(2, 3))).Float64()
	if by := 100 * (661.0 + 64) / 861; math.Abs(got-by) > 0.1 || math.Round(got) != 84 {
		t.Errorf("%.2f percent, and by hand %.2f", got, by)
	}
	// A second rule gives almost the same: divide the oxygen of the fat as all
	// oxygen is divided in the products, 110 atoms to 52.
	other, _ := hundred(shareInCO2(fat, big.NewRat(2*n.co2, 2*n.co2+n.h2o))).Float64()
	if math.Abs(other-got) > 0.5 {
		t.Errorf("the second rule gives %.2f percent, far from %.2f", other, got)
	}
	// No rule can leave the range from the carbon to the carbon with all oxygen.
	low, high := shareInCO2(fat, whole(0)), shareInCO2(fat, whole(1))
	if low.FloatString(2) != "0.77" || high.FloatString(2) != "0.88" {
		t.Errorf("the limits are %s and %s, want 0.77 and 0.88", low.FloatString(4), high.FloatString(4))
	}
}

// The second fat, tristearin C57H110O6, by hand: carbon 684.627, hydrogen
// 110.880 and oxygen 95.994, in all 891.501. With 4 of the 6 oxygen atoms the
// carbon dioxide has 748.623 of it, or 83.97 percent. For 10 kg, 81.5 O2 weigh
// 29.252 kg.
func TestSecondFat(t *testing.T) {
	fat, n := balanced(t, "C57H110O6")
	if fat.weight() != 891501 {
		t.Errorf("one molecule weighs %d, want 891501", fat.weight())
	}
	if got := hundred(shareInCO2(fat, big.NewRat(2, 3))).FloatString(2); got != "83.97" {
		t.Errorf("%s percent of the mass in carbon dioxide, want 83.97", got)
	}
	if got := big.NewRat(10*n.o2*oxygen.weight(), n.fat*fat.weight()).FloatString(3); got != "29.252" {
		t.Errorf("%s kg of oxygen, want 29.252", got)
	}
}

func TestOutput(t *testing.T) {
	var b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for name, lines := range map[string]int{"masses.csv": 6, "rules.csv": 6, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-fat", "C6H6"}, {"-fat", "C0H2O6"}, {"-fat", "CH2O9"}, {"-kg", "0"}, {"-rule", "2"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
