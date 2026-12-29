package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"slices"
	"strings"
	"testing"
)

// Each test starts its own random numbers with a fixed seed, so it gives the
// same result each time.
func newRNG() *rand.Rand { return rand.New(rand.NewPCG(7, 9)) }

var standard = machine{peaks: 60, seen: 0.3}

// listSpread is how much the share of reversed winners differs from one list to
// the next, as a standard deviation. We measured it once on 300 lists of shuffled
// letters with 4,000 spectra each: 0.0029 is left when the chance of the spectra
// is taken away. The mean of these lists was 0.4999, with an error of 0.0005.
const listSpread = 0.0029

// With random spectra the two halves win equally often. A made-up list has the
// letters of each real peptide in a random order, with the last one in its
// place, and such a peptide read backwards is as likely as itself. So chance
// favours neither half. The test takes 100 lists with 600 spectra each. The
// share of the reversed winners may be off by 4 standard errors, 0.0082.
func TestRandomSpectra(t *testing.T) {
	rng := newRNG()
	const lists, spectra = 100, 600
	reversed := 0
	for range lists {
		list := database()
		half := len(list) / 2
		for i, p := range list[:half] {
			b := []byte(p.letters)
			rng.Shuffle(len(b)-1, func(i, j int) { b[i], b[j] = b[j], b[i] })
			list[i] = newPeptide(p.protein, string(b), false)
			list[half+i] = newPeptide(p.protein, backwards(string(b)), true)
		}
		reversed += tally(search(rng, list, standard, spectra, 0))[0].Reversed
	}
	share := float64(reversed) / (lists * spectra)
	limit := 4 * math.Sqrt(0.25/(lists*spectra)+listSpread*listSpread/lists)
	t.Logf("a share %.4f of the winners is reversed, limit %.4f", share, limit)
	if math.Abs(share-0.5) > limit {
		t.Errorf("a share %g of the winners is reversed, want 0.5", share)
	}
}

// One list has its own small lean. In the list of yeast the reversed half won
// 50.4 and 50.3 percent in two runs of 200,000 random spectra. The test searches
// 40,000 of them and permits 4 standard errors, with the spread from list to
// list in them. All winners are wrong.
func TestRandomSpectraWithYeast(t *testing.T) {
	for _, l := range tally(search(newRNG(), database(), standard, 40000, 0)) {
		n := float64(l.Real + l.Reversed)
		share := float64(l.Reversed) / n
		t.Logf("score %d and more: %d real, %d reversed, share %.4f", l.Score, l.Real, l.Reversed, share)
		if n >= 100 && math.Abs(share-0.5) > 4*math.Sqrt(0.25/n+listSpread*listSpread) {
			t.Errorf("score %d: %d real and %d reversed winners", l.Score, l.Real, l.Reversed)
		}
		if l.Wrong != l.Real {
			t.Errorf("score %d: %d of %d real winners are wrong, and all must be", l.Score, l.Wrong, l.Real)
		}
	}
}

// In a mixture the number of reversed winners agrees with the true number of
// wrong ones among the real winners, at each score. The difference of two such
// counts has a standard error of the root of their sum, and 4 of these are
// permitted.
func TestReversedCountTheWrong(t *testing.T) {
	for _, share := range []float64{0.2, 0.5, 0.8} {
		for _, l := range tally(search(newRNG(), database(), standard, 20000, share)) {
			sum := float64(l.Wrong + l.Reversed)
			if math.Abs(float64(l.Wrong-l.Reversed)) > 4*math.Sqrt(sum)+1 {
				t.Errorf("true share %g, score %d: %d wrong and %d reversed", share, l.Score, l.Wrong, l.Reversed)
			}
		}
	}
}

// Two pieces of one peptide can weigh almost the same. One peak between them
// counts once, and two peaks count twice. A peak 0.6 Da away does not count.
func TestPeakCountsOnce(t *testing.T) {
	p := peptide{sorted: []float64{300, 300.2, 500}}
	for _, c := range []struct {
		peaks []float64
		want  int
	}{{[]float64{300.1}, 1}, {[]float64{300, 300.1}, 2}, {[]float64{300, 300.1, 300.2}, 2}, {[]float64{299.4, 300.1, 499.6}, 2}, {nil, 0}} {
		if got := p.score(c.peaks); got != c.want {
			t.Errorf("the peaks %v score %d, want %d", c.peaks, got, c.want)
		}
	}
}

// When each piece is seen, the right peptide wins each time.
func TestCompleteSpectra(t *testing.T) {
	for i, one := range search(newRNG(), database(), machine{60, 1}, 2000, 1) {
		if !one.right {
			t.Fatalf("spectrum %d has a wrong winner with a score of %d", i, one.score)
		}
	}
}

// The peptide PEPTIDE is the usual example of the textbooks: the whole has a
// mass of 799.360 Da, b2 is 227.103 and y1 is 148.060. The piece y1 of a peptide
// that ends in K is 147.113 and of one that ends in R 175.119.
func TestKnownMasses(t *testing.T) {
	p := newPeptide("", "PEPTIDE", false)
	for _, c := range []struct {
		name      string
		got, want float64
	}{
		{"PEPTIDE", p.mass(), 799.360}, {p.pieceName(1), p.pieces[1], 227.103}, {p.pieceName(6), p.pieces[6], 148.060},
		{"y1 of K", newPeptide("", "GK", false).pieces[1], 147.113}, {"y1 of R", newPeptide("", "GR", false).pieces[1], 175.119},
	} {
		if math.Abs(c.got-c.want) > 0.001 {
			t.Errorf("%s has a mass of %g, want %g", c.name, c.got, c.want)
		}
	}
	if p.pieceName(1) != "b2" || p.pieceName(6) != "y1" {
		t.Errorf("the names are %s and %s", p.pieceName(1), p.pieceName(6))
	}
}

// UniProt gives 908 amino acids and 102,035 Da for P31539, and 416 and 44,738 Da
// for P00560. These are means over all isotopes. The sum of the most common
// isotopes is lower by less than a tenth of a percent.
func TestProteins(t *testing.T) {
	for _, c := range []struct {
		sequence string
		length   int
		mass     float64
	}{{hsp104, 908, 102035}, {pgk1, 416, 44738}} {
		got := newPeptide("", c.sequence, false).mass()
		if len(c.sequence) != c.length || got > c.mass || got < 0.999*c.mass {
			t.Errorf("%d amino acids and %g Da, want %d and %g", len(c.sequence), got, c.length, c.mass)
		}
		if strings.Join(cut(c.sequence), "") != c.sequence {
			t.Error("the cut peptides do not make the protein again")
		}
	}
	if got := cut("AKPGRDEKKF"); !slices.Equal(got, []string{"AKPGR", "DEK", "K", "F"}) {
		t.Errorf("the cuts are %v", got)
	}
}

// Each reversed peptide has the length and the mass of its real one. None is a
// real one, also when L and I count as one letter, because they weigh the same.
func TestReversedPeptides(t *testing.T) {
	list := database()
	half := len(list) / 2
	same := strings.NewReplacer("I", "L")
	real := map[string]bool{}
	for _, p := range list[:half] {
		real[same.Replace(p.letters)] = true
	}
	if len(real) != half || half != 73 {
		t.Errorf("%d real peptides and %d different ones, want 73", half, len(real))
	}
	for i, p := range list[half:] {
		if real[same.Replace(p.letters)] {
			t.Errorf("%s is a real peptide too", p.letters)
		}
		if math.Abs(p.mass()-list[i].mass()) > 1e-9 || !p.reversed || list[i].reversed {
			t.Errorf("%s does not belong to %s", p.letters, list[i].letters)
		}
		if top := slices.Max(p.pieces); top > heaviest-window {
			t.Errorf("%s has a piece of %g Da, outside the range of the random peaks", p.letters, top)
		}
	}
	if backwards("ALLDEVVK") != "VVEDLLAK" {
		t.Errorf("ALLDEVVK backwards is %s", backwards("ALLDEVVK"))
	}
}

func TestOutput(t *testing.T) {
	var a, b strings.Builder
	dir := t.TempDir()
	if err := run([]string{"-spectra", "500", "-out", dir}, &a); err != nil {
		t.Fatal(err)
	}
	if err := run([]string{"-spectra", "500"}, &b); err != nil {
		t.Fatal(err)
	}
	if a.String() != b.String() {
		t.Error("two runs with one seed differ")
	}
	for name, lines := range map[string]int{"peptides.csv": 75, "spectrum.csv": 62, "scores.csv": 0, "summary.json": 0} {
		data, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got := strings.Count(string(data), "\n"); lines > 0 && got != lines {
			t.Errorf("%s has %d lines, want %d", name, got, lines)
		}
	}
	for _, args := range [][]string{{"-spectra", "5"}, {"-true", "2"}, {"-seen", "NaN"}, {"-peaks", "0"}} {
		if err := run(args, &b); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
