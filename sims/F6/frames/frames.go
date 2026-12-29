package main

import (
	"fmt"
	"math"
	"math/rand/v2"
	"strconv"
	"strings"

	"github.com/tamnd/biology-handbook/sims/lib/seq"
)

// settings holds the numbers that the flags can change.
type settings struct {
	gc, readings, letters, strands int
	seed                           uint64
}

// lengths are the numbers of codons for which the program counts open frames.
var lengths = []int{20, 50, 100, 150, 200}

// readToStop draws one codon after the other until a stop comes. It gives the
// number of codons, with the stop.
func readToStop(dice *rand.Rand, gc int) int {
	codons := 0
	for {
		codons++
		meaning, _ := seq.Meaning(seq.Random(dice, 3, gc))
		if meaning == seq.Stop {
			return codons
		}
	}
}

// codonChance is the exact chance that three random letters are this codon.
func codonChance(codon string, gc int) float64 {
	chance := 1.0
	for _, letter := range codon {
		if letter == 'G' || letter == 'C' {
			chance *= float64(gc) / 200 // G and C share the gc letters of 100
		} else {
			chance *= float64(100-gc) / 200
		}
	}
	return chance
}

// stopChance is the exact chance that a random codon is a stop.
func stopChance(gc int) float64 {
	return codonChance("TAA", gc) + codonChance("TAG", gc) + codonChance("TGA", gc)
}

// countFrames counts the open frames of both strands, in all six readings, that
// have each of the lengths or more.
func countFrames(strand string) ([]int, error) {
	other, err := seq.ReverseComplement(strand)
	if err != nil {
		return nil, err
	}
	count := make([]int, len(lengths))
	for _, s := range []string{strand, other} {
		for shift := range 3 {
			for _, frame := range seq.OpenFrames(s, shift, lengths[0]) {
				for i, least := range lengths {
					if frame.Codons >= least {
						count[i]++
					}
				}
			}
		}
	}
	return count, nil
}

// expectedInOneReading is the exact mean number of open frames with at least so
// many codons before the stop, in a row of random codons.
//
// Take each stop of the row and look back. The codons before it, least - 1 of
// them, must not be stops. Farther back, an ATG must come before another stop
// comes and before the row ends. The sum over all places of the stop is the
// mean.
func expectedInOneReading(codons, least, gc int) float64 {
	stop, start := stopChance(gc), codonChance("ATG", gc)
	noStop := math.Pow(1-stop, float64(least-1))
	mean := 0.0
	for place := least; place < codons; place++ { // the codons before the stop
		farther := float64(place - least + 1)
		startFirst := start / (start + stop) * (1 - math.Pow(1-start-stop, farther))
		mean += stop * noStop * startFirst
	}
	return mean
}

// expectedFrames is the exact mean for the six readings of a random strand. The
// other strand has the same shares of letters, so it counts twice.
func expectedFrames(letters, least, gc int) float64 {
	mean := 0.0
	for shift := range 3 {
		mean += 2 * expectedInOneReading((letters-shift)/3, least, gc)
	}
	return mean
}

// study does all the work of the program.
func study(s settings) (result, error) {
	var text strings.Builder
	fmt.Fprintf(&text, "seed %d, %d letters of 100 are G or C\n", s.seed, s.gc)

	// Part 1. Each part has random numbers of its own, so that a change of one
	// flag does not change the other part.
	dice := rand.New(rand.NewPCG(s.seed, 1))
	times := make(map[int]int) // how often the stop came as codon 1, 2, 3 and so on
	total, longest, over100 := 0, 0, 0
	for range s.readings {
		codons := readToStop(dice, s.gc)
		times[codons]++
		total += codons
		longest = max(longest, codons)
		if codons > 100 {
			over100++
		}
	}
	mean, stop := float64(total)/float64(s.readings), stopChance(s.gc)
	fmt.Fprintf(&text, "\n%d times: read codons until the first stop\n", s.readings)
	fmt.Fprintf(&text, "mean number of codons, with the stop: %.2f (exact %.2f)\n", mean, 1/stop)
	fmt.Fprintf(&text, "no stop in the first 100 codons: %d times (exact mean %.1f)\n",
		over100, float64(s.readings)*math.Pow(1-stop, 100))
	fmt.Fprintf(&text, "longest reading: %d codons\n\n", longest)
	writeBars(&text, times, s.readings)

	// Part 2.
	dice = rand.New(rand.NewPCG(s.seed, 2))
	first := make([]int, len(lengths)) // the counts of the first strand
	sum := make([]int, len(lengths))   // the counts of all strands together
	for i := range s.strands {
		count, err := countFrames(seq.Random(dice, s.letters, s.gc))
		if err != nil {
			return result{}, err
		}
		if i == 0 {
			first = count
		}
		for j := range sum {
			sum[j] += count[j]
		}
	}
	fmt.Fprintf(&text, "\nopen frames in random strands of %d letters\n", s.letters)
	fmt.Fprintf(&text, "codons     first strand  mean of %-5d exact mean\n", s.strands)
	frameRows := [][]string{{"codons_at_least", "first_strand", "mean_of_strands", "expected"}}
	means := make(map[string]any)
	for i, least := range lengths {
		found, exact := float64(sum[i])/float64(s.strands), expectedFrames(s.letters, least, s.gc)
		fmt.Fprintf(&text, "%3d or more %11d %14.2f %10.2f\n", least, first[i], found, exact)
		frameRows = append(frameRows, []string{strconv.Itoa(least), strconv.Itoa(first[i]), number(found), number(exact)})
		means[strconv.Itoa(least)] = found
	}

	stopRows := [][]string{{"codons_with_the_stop", "readings", "expected"}}
	for codons := 1; codons <= longest; codons++ {
		exact := float64(s.readings) * stop * math.Pow(1-stop, float64(codons-1))
		stopRows = append(stopRows, []string{strconv.Itoa(codons), strconv.Itoa(times[codons]), number(exact)})
	}
	return result{
		text:   text.String(),
		tables: map[string][][]string{"stops.csv": stopRows, "frames.csv": frameRows},
		summary: map[string]any{
			"simulated": true, "seed": s.seed, "gc_percent": s.gc, "readings": s.readings, "strands": s.strands, "letters": s.letters,
			"mean_codons_to_stop": mean, "expected_codons_to_stop": 1 / stop,
			"readings_over_100_codons": over100, "longest_reading": longest, "mean_open_frames_at_least": means,
		},
	}, nil
}

// writeBars draws how many readings ended in the codons 1 to 10, 11 to 20 and so
// on. One sign # stands for 1 percent of the readings.
func writeBars(text *strings.Builder, times map[int]int, readings int) {
	const groups = 10
	var count [groups + 1]int // the last group is for more than 100 codons
	for codons, n := range times {
		count[min((codons-1)/10, groups)] += n
	}
	for i, n := range count {
		name := fmt.Sprintf("%d to %d", 10*i+1, 10*i+10)
		if i == groups {
			name = "over 100"
		}
		percent := int(math.Round(100 * float64(n) / float64(readings)))
		line := fmt.Sprintf("%9s %6d %s", name, n, strings.Repeat("#", percent))
		fmt.Fprintln(text, strings.TrimRight(line, " "))
	}
}
