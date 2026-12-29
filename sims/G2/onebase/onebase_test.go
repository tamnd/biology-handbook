package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// The protein of human beta-globin, 147 amino acids with the first Met, as
// UniProt gives it in the entry P68871.
const globinProtein = "MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH"

func beta(t *testing.T) gene {
	t.Helper()
	g, err := readGene(globin)
	if err != nil {
		t.Fatal(err)
	}
	return g
}

// The full count: 61 codons with 9 changes each are 549, and 134 are silent,
// 392 missense and 23 nonsense.
func TestAll549Changes(t *testing.T) {
	c := countAll(senseCodons())
	if len(senseCodons()) != 61 || c.all() != 549 {
		t.Errorf("%d codons and %d changes, want 61 and 549", len(senseCodons()), c.all())
	}
	if c.class(silent) != 134 || c.class(missense) != 392 || c.class(nonsense) != 23 {
		t.Errorf("silent %d, missense %d, nonsense %d, want 134, 392 and 23", c.class(silent), c.class(missense), c.class(nonsense))
	}
	for place := range 3 {
		if n := c[0][place] + c[1][place] + c[2][place]; n != 183 {
			t.Errorf("%d changes at base %d, want 183", n, place+1)
		}
	}
}

// The 23 changes that give a stop, counted from the other side: 3 stops have 27
// neighbours, and 4 of these are changes from one stop to another (TAA to TAG
// and back, TAA to TGA and back).
func TestNonsenseFromTheStops(t *testing.T) {
	neighbours, stops := 0, 0
	allChanges([]string{"TAA", "TAG", "TGA"}, func(_ string, _ int, after string) {
		neighbours++
		if meaning(after) == stop {
			stops++
		}
	})
	if neighbours != 27 || stops != 4 {
		t.Errorf("%d neighbours, %d of them stops", neighbours, stops)
	}
}

// No change of the middle base is silent. Among the codons for amino acids
// there is no exception.
func TestMiddleBase(t *testing.T) {
	if n := countAll(senseCodons())[silent][1]; n != 0 {
		t.Errorf("%d silent changes of the middle base", n)
	}
}

func TestGeneMakesBetaGlobin(t *testing.T) {
	protein := ""
	for _, codon := range beta(t).codons {
		protein += string(meaning(codon))
	}
	if protein != globinProtein {
		t.Errorf("the gene gives %s", protein)
	}
}

// The sickle cell change, rs334, has the name c.20A>T and puts Val in place of
// Glu in codon 7 (Glu6 in papers that do not count the first Met).
func TestSickleChange(t *testing.T) {
	got, err := beta(t).oneChange("20T")
	if err != nil || !strings.Contains(got, "c.20A>T is in codon 7: GAG (Glu) becomes GTG (Val). It is missense.") {
		t.Errorf("%q, %v", got, err)
	}
}

// chiSquare says how far the random run is from the exact shares.
func chiSquare(codons []string, transition float64, changes int, seed uint64) float64 {
	rng := rand.New(rand.NewPCG(seed, 1))
	var hits [3]float64
	for range changes {
		codon, _, after := randomChange(rng, codons, transition)
		hits[classify(codon, after)]++
	}
	sum := 0.0
	for k, share := range expected(codons, transition) {
		want := share * float64(changes)
		sum += (hits[k] - want) * (hits[k] - want) / want
	}
	return sum
}

// The random run agrees with the exact count: in the code with one copy of each
// of the 61 codons, and in the gene, with and without more transitions. For
// each case the test adds the chi-square of 20 runs with 20 seeds, 10,000
// changes each. The sum has 40 degrees of freedom and the mean 40. A correct
// program goes above 82 with a chance of about 1 in 10,000.
func TestRandomRunAgrees(t *testing.T) {
	for _, c := range []struct {
		name       string
		codons     []string
		transition float64
	}{{"code", senseCodons(), 1}, {"gene", beta(t).codons, 1}, {"gene, more transitions", beta(t).codons, 4}} {
		sum := 0.0
		for seed := range uint64(20) {
			sum += chiSquare(c.codons, c.transition, 10000, seed)
		}
		if sum > 82 {
			t.Errorf("%s: chi-square %.1f, want about 40", c.name, sum)
		}
	}
}

// With equal chances the expected shares are the counts over their total. With
// no transitions they are the counts of the other changes over 366.
func TestExpectedShares(t *testing.T) {
	share := expected(senseCodons(), 1)
	for k, n := range []float64{134, 392, 23} {
		if math.Abs(share[k]-n/549) > 1e-12 {
			t.Errorf("%s: %g, want %g", classNames[k], share[k], n/549)
		}
	}
	// 62 of the 134 silent, 116 of the 392 missense and 5 of the 23 nonsense
	// changes are transitions, counted with a separate Python script. A codon
	// has 3 transitions and 6 other changes: 183 and 366.
	share = expected(senseCodons(), 0)
	for k, n := range []float64{134 - 62, 392 - 116, 23 - 5} {
		if math.Abs(share[k]-n/366) > 1e-12 {
			t.Errorf("no transitions, %s: %g, want %g", classNames[k], share[k], n/366)
		}
	}
}

func TestOutput(t *testing.T) {
	var screen strings.Builder
	folder := t.TempDir()
	if err := run([]string{"-change", "20T", "-out", folder}, &screen); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"result.txt", "code.csv", "classes.csv", "random.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(folder, name)); err != nil {
			t.Error(err)
		}
	}
	data, err := os.ReadFile(filepath.Join(folder, "code.csv"))
	if lines := strings.Count(string(data), "\n"); err != nil || lines != 549+2 {
		t.Errorf("code.csv has %d lines, %v", lines, err)
	}
}

func TestBadInput(t *testing.T) {
	var screen strings.Builder
	for _, args := range [][]string{{"-changes", "5"}, {"-transition", "-1"}, {"-transition", "NaN"}, {"-change", "20A"}, {"-change", "T"},
		{"-change", "442A"}, {"-change", "20N"}, {"-file", "no-such-file"}} {
		if err := run(args, &screen); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
	for _, fasta := range []string{"", "ATGTAA", ">x\nATGNNNTAA", ">x\nATGAATA", ">x\nATGAAA", ">x\nATGTAAAAATAA", ">x\nAAATAA"} {
		if _, err := readGene(fasta); err == nil {
			t.Errorf("no error for %q", fasta)
		}
	}
	if g, err := readGene(">x\naug\r\naaauaa\n"); err != nil || len(g.codons) != 2 {
		t.Errorf("RNA in small letters: %v, %v", g, err)
	}
}
