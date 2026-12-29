// Command match names made-up spectra with a list of real peptides and the same
// peptides read backwards. It is the simulation of F7, Chapter 14.
//
//	go run ./F7/match -out F7/match/out
//
// The program cuts two proteins of baker's yeast, Hsp104 and Pgk1, after each K
// and R that has no P behind it, as trypsin does, and keeps the peptides of 7
// to 20 amino acids. For each real peptide it makes a reversed one: the last
// letter stays, and the others stand in the opposite order. A reversed peptide
// has the same length and the same mass, and none of them is in the two proteins.
//
// When a peptide breaks at one bond, the front piece (b) and the back piece (y)
// have masses that the sequence gives. A spectrum is here a list of peak masses.
// A random spectrum has peaks at random places. A true one is made from a real
// peptide: each piece is seen with a chance, and random peaks fill the rest.
// The score of a peptide is the number of its pieces that have a peak at their
// place. The peptide with the highest score wins, and chance decides between
// equals.
//
// A reversed winner is wrong for sure. A wrong winner falls on either half with
// about the same chance, so the number of reversed winners tells how many of the real
// winners are wrong. The program knows the truth and prints both numbers.
//
// It prints two tables and, with -out, writes scores.csv (the tables),
// peptides.csv (the list), spectrum.csv (one true spectrum with the names of its
// peaks) and summary.json.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"slices"
	"strconv"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "match:", err)
		os.Exit(1)
	}
}

const (
	shortest = 7      // amino acids in a peptide of the list
	longest  = 20     // amino acids in a peptide of the list
	heaviest = 2500.0 // the random peaks lie between 0 and this mass, in Da
	window   = 0.5    // a peak counts for a piece when it is at most so far away, in Da
	shift    = 0.1    // a measured piece is off by at most so much, in Da
)

// machine says how the spectra are made.
type machine struct {
	peaks int     // in each spectrum
	seen  float64 // the chance that a piece of a true peptide gives a peak
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("match", flag.ContinueOnError)
	fs.SetOutput(w)
	spectra := fs.Int("spectra", 10000, "the number of spectra in each of the two sets, from 100 to 1000000")
	share := fs.Float64("true", 0.5, "the share of true spectra in the mixture, from 0 to 1")
	seen := fs.Float64("seen", 0.3, "the chance that a piece of a true peptide gives a peak, from 0 to 1")
	peaks := fs.Int("peaks", 60, "the number of peaks in a spectrum, from 1 to 1000")
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	out := fs.String("out", "", "the folder for the output files; with none, the program only prints")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *spectra < 100 || *spectra > 1000000 || *peaks < 1 || *peaks > 1000 {
		return errors.New("-spectra must be from 100 to 1000000 and -peaks from 1 to 1000")
	}
	if !(*share >= 0 && *share <= 1 && *seen >= 0 && *seen <= 1) {
		return errors.New("-true and -seen must be from 0 to 1")
	}
	rng := rand.New(rand.NewPCG(*seed, 1))
	list := database()
	m := machine{*peaks, *seen}
	random := tally(search(rng, list, m, *spectra, 0))
	mixed := tally(search(rng, list, m, *spectra, *share))

	fmt.Fprintf(w, "%d real peptides of Hsp104 and Pgk1 and %d reversed ones. Winners with at least this score:\n", len(list)/2, len(list)/2)
	report(w, fmt.Sprintf("%d random spectra", *spectra), random)
	report(w, fmt.Sprintf("%d spectra, %g %% of them true", *spectra, 100**share), mixed)
	cut := strict(mixed)
	if cut.Score > 0 {
		fmt.Fprintf(w, "\nFrom score %d on, reversed winners are at most 1 %% of the real ones: %d real, %d reversed, %d wrong in truth.\n", cut.Score, cut.Real, cut.Reversed, cut.Wrong)
	}
	if *out == "" {
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up spectra: go run ./F7/match -spectra %d -true %g -seen %g -peaks %d -seed %d -out F7/match/out\n", *spectra, *share, *seen, *peaks, *seed)
	for name, rows := range map[string][][]string{
		"scores.csv": scoreRows(random, mixed), "peptides.csv": peptideRows(list), "spectrum.csv": spectrumRows(rng, list, m),
	} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_spectra": true, "seed": *seed, "spectra_in_each_set": *spectra, "true_share": *share, "seen": *seen, "peaks": *peaks,
		"real_peptides": len(list) / 2, "random": random, "mixture": mixed, "score_with_at_most_one_percent_reversed": cut,
	})
}

// winner is the result for one spectrum.
type winner struct {
	score    int
	reversed bool
	right    bool // the winner is the peptide of a true spectrum
}

// search makes the spectra and finds the winner for each one. The first ones, up
// to the share, are true.
func search(rng *rand.Rand, list []peptide, m machine, spectra int, share float64) []winner {
	winners := make([]winner, spectra)
	for i := range winners {
		source := -1
		if float64(i) < share*float64(spectra) {
			source = rng.IntN(len(list) / 2) // the first half of the list is real
		}
		best, score := match(rng, list, m.spectrum(rng, list, source))
		winners[i] = winner{score, list[best].reversed, best == source}
	}
	return winners
}

// spectrum gives the peaks in order of mass. The source is the place of a real
// peptide in the list, or -1 for a random spectrum.
func (m machine) spectrum(rng *rand.Rand, list []peptide, source int) []float64 {
	peaks := []float64{}
	if source >= 0 {
		for _, mass := range list[source].pieces {
			if rng.Float64() < m.seen {
				peaks = append(peaks, mass+shift*(2*rng.Float64()-1))
			}
		}
	}
	for len(peaks) < m.peaks {
		peaks = append(peaks, heaviest*rng.Float64())
	}
	slices.Sort(peaks)
	return peaks
}

// match gives the place and the score of the best peptide. Among n equals each
// one wins with the chance 1/n.
func match(rng *rand.Rand, list []peptide, peaks []float64) (best, score int) {
	score = -1
	equals := 0
	for i, p := range list {
		s := p.score(peaks)
		if s > score {
			best, score, equals = i, s, 1
		} else if s == score {
			equals++
			if rng.IntN(equals) == 0 {
				best = i
			}
		}
	}
	return best, score
}

// score is the number of pieces with a peak at their place. A peak counts once,
// also when two pieces weigh almost the same. The pieces and the peaks are in
// order of mass, and each piece takes the first peak that is free.
func (p peptide) score(peaks []float64) int {
	n, free := 0, 0
	for _, mass := range p.sorted {
		i, _ := slices.BinarySearch(peaks[free:], mass-window)
		free += i
		if free < len(peaks) && peaks[free] <= mass+window {
			n++
			free++
		}
	}
	return n
}

// level counts the winners with at least one score.
type level struct {
	Score    int `json:"score"`
	Real     int `json:"real"`
	Reversed int `json:"reversed"`
	Wrong    int `json:"wrong_among_the_real"`
}

// tally gives one level for each score, from zero to the highest one.
func tally(winners []winner) []level {
	most := 0
	for _, one := range winners {
		most = max(most, one.score)
	}
	levels := make([]level, most+1)
	for s := range levels {
		levels[s].Score = s
		for _, one := range winners {
			switch {
			case one.score < s:
			case one.reversed:
				levels[s].Reversed++
			default:
				levels[s].Real++
				if !one.right {
					levels[s].Wrong++
				}
			}
		}
	}
	return levels
}

// strict is the first level at which the reversed winners are at most one
// percent of the real ones, or an empty level when there is none.
func strict(levels []level) level {
	for _, l := range levels {
		if 100*l.Reversed <= l.Real {
			return l
		}
	}
	return level{}
}

func report(w io.Writer, title string, levels []level) {
	fmt.Fprintf(w, "\n%s:\n%6s %8s %9s %22s\n", title, "score", "real", "reversed", "wrong among the real")
	for i, l := range levels {
		// Levels that say the same as the next one are left out.
		if i+1 < len(levels) && l.Real == levels[i+1].Real && l.Reversed == levels[i+1].Reversed {
			continue
		}
		fmt.Fprintf(w, "%6d %8d %9d %22d\n", l.Score, l.Real, l.Reversed, l.Wrong)
	}
}

func scoreRows(random, mixed []level) [][]string {
	rows := [][]string{{"mixture", "score", "real", "reversed", "wrong_among_the_real"}}
	for i, levels := range [][]level{random, mixed} {
		for _, l := range levels {
			rows = append(rows, []string{strconv.Itoa(i), strconv.Itoa(l.Score), strconv.Itoa(l.Real), strconv.Itoa(l.Reversed), strconv.Itoa(l.Wrong)})
		}
	}
	return rows
}

func peptideRows(list []peptide) [][]string {
	rows := [][]string{{"protein", "peptide", "reversed", "mass"}}
	half := len(list) / 2
	for i, p := range list[:half] {
		rows = append(rows, []string{p.protein, p.letters, list[half+i].letters, strconv.FormatFloat(p.mass(), 'f', 4, 64)})
	}
	return rows
}

// spectrumRows makes one true spectrum of the peptide ALLDEVVK of Pgk1 and names
// each peak that lies at the place of a piece. The heights are left out,
// because the score does not use them.
func spectrumRows(rng *rand.Rand, list []peptide, m machine) [][]string {
	source := slices.IndexFunc(list, func(p peptide) bool { return p.letters == "ALLDEVVK" })
	rows := [][]string{{"mass", "piece"}}
	for _, peak := range m.spectrum(rng, list, source) {
		name := ""
		for i, mass := range list[source].pieces {
			if math.Abs(peak-mass) <= window {
				name = list[source].pieceName(i)
			}
		}
		rows = append(rows, []string{strconv.FormatFloat(peak, 'f', 2, 64), name})
	}
	return rows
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
