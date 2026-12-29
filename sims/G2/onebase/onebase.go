package main

import (
	"errors"
	"fmt"
	"math"
	"math/rand/v2"
	"strconv"
	"strings"
)

// The standard code, with the bases in the order T, C, A, G at each place of
// the codon. A star is a stop.
const (
	bases = "TCAG"
	code  = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
	stop  = '*'
)

var names = map[byte]string{'A': "Ala", 'R': "Arg", 'N': "Asn", 'D': "Asp", 'C': "Cys", 'Q': "Gln", 'E': "Glu", 'G': "Gly", 'H': "His", 'I': "Ile",
	'L': "Leu", 'K': "Lys", 'M': "Met", 'F': "Phe", 'P': "Pro", 'S': "Ser", 'T': "Thr", 'W': "Trp", 'Y': "Tyr", 'V': "Val", stop: "stop"}

// meaning gives the amino acid of a codon, or a star for a stop.
func meaning(codon string) byte {
	n := 0
	for i := range 3 {
		n = 4*n + strings.IndexByte(bases, codon[i])
	}
	return code[n]
}

// senseCodons lists the 61 codons that stand for an amino acid.
func senseCodons() []string {
	var all []string
	for n := range 64 {
		codon := string([]byte{bases[n/16], bases[n/4%4], bases[n%4]})
		if meaning(codon) != stop {
			all = append(all, codon)
		}
	}
	return all
}

// A class says what a change does to the protein.
type class int

const (
	silent   class = iota // the same amino acid
	missense              // another amino acid
	nonsense              // a stop
)

var classNames = [3]string{"silent", "missense", "nonsense"}

// put gives the codon with another base at the place 0, 1 or 2.
func put(codon string, place int, base byte) string {
	return codon[:place] + string(base) + codon[place+1:]
}

// classify says what happens when one codon becomes another.
func classify(before, after string) class {
	switch meaning(after) {
	case meaning(before):
		return silent
	case stop:
		return nonsense
	}
	return missense
}

// isTransition is true for A<->G and C<->T, the changes between two bases of
// like shape. T and C stand first in bases, and A and G last.
func isTransition(before, after byte) bool {
	return strings.IndexByte(bases, before)/2 == strings.IndexByte(bases, after)/2
}

// Counts holds the number of changes of each class at each place of the codon.
type counts [3][3]int

func (c counts) class(k class) int { return c[k][0] + c[k][1] + c[k][2] }
func (c counts) all() int          { return c.class(silent) + c.class(missense) + c.class(nonsense) }

// allChanges calls see for each change of one base in the codons, nine for
// each codon.
func allChanges(codons []string, see func(codon string, place int, after string)) {
	for _, codon := range codons {
		for place := range 3 {
			for i := range bases {
				if bases[i] != codon[place] {
					see(codon, place, put(codon, place, bases[i]))
				}
			}
		}
	}
}

// countAll counts all changes of one base in the codons.
func countAll(codons []string) counts {
	var c counts
	allChanges(codons, func(codon string, place int, after string) { c[classify(codon, after)][place]++ })
	return c
}

// expected gives the share of each class when a transition is so many times as
// likely as each other change.
func expected(codons []string, transition float64) [3]float64 {
	var share [3]float64
	total := 0.0
	allChanges(codons, func(codon string, place int, after string) {
		weight := 1.0
		if isTransition(codon[place], after[place]) {
			weight = transition
		}
		share[classify(codon, after)] += weight
		total += weight
	})
	for k := range share {
		share[k] /= total
	}
	return share
}

// randomChange takes a base of the codons by chance and changes it. Of the three
// other bases one is a transition, and it comes as often as -transition says.
func randomChange(rng *rand.Rand, codons []string, transition float64) (codon string, place int, after string) {
	base := rng.IntN(3 * len(codons))
	codon, place = codons[base/3], base%3
	old := strings.IndexByte(bases, codon[place])
	other := old ^ 1 // the other base of the same shape
	if rng.Float64()*(transition+2) >= transition {
		other = 2 - old/2*2 + rng.IntN(2) // one of the two bases of the other shape
	}
	return codon, place, put(codon, place, bases[other])
}

// A gene is the coding part of a gene, without its stop.
type gene struct {
	name   string
	codons []string
}

// readGene reads the first sequence of a FASTA text. It must begin with a start
// codon and end with the first stop.
func readGene(fasta string) (gene, error) {
	lines := strings.Split(strings.TrimSpace(fasta), "\n")
	if !strings.HasPrefix(lines[0], ">") {
		return gene{}, errors.New("a FASTA file starts with a line that begins with >")
	}
	g := gene{name: strings.TrimSpace(lines[0][1:])}
	var letters strings.Builder
	for _, line := range lines[1:] {
		if strings.HasPrefix(line, ">") {
			break
		}
		letters.WriteString(strings.ToUpper(strings.TrimSpace(line)))
	}
	dna := strings.ReplaceAll(letters.String(), "U", "T")
	if strings.Trim(dna, bases) != "" {
		return gene{}, errors.New("the sequence has a letter that is not A, C, G, T or U")
	}
	if len(dna) < 6 || len(dna)%3 != 0 {
		return gene{}, fmt.Errorf("the sequence has %d bases, and a coding sequence has 3 for each codon", len(dna))
	}
	for i := 0; i < len(dna); i += 3 {
		g.codons = append(g.codons, dna[i:i+3])
	}
	for i, codon := range g.codons {
		if last := i == len(g.codons)-1; (meaning(codon) == stop) != last {
			return gene{}, fmt.Errorf("codon %d is %s, and the only stop must be the last codon", i+1, codon)
		}
	}
	if g.codons[0] != "ATG" {
		return gene{}, fmt.Errorf("the first codon is %s and not ATG", g.codons[0])
	}
	g.codons = g.codons[:len(g.codons)-1]
	return g, nil
}

// oneChange tells what a change such as 20T does to the gene.
func (g gene) oneChange(change string) (string, error) {
	last := len(change) - 1
	number, err := strconv.Atoi(change[:last])
	base := strings.ToUpper(change[last:])
	if err != nil || number < 1 || number > 3*len(g.codons) || !strings.Contains(bases, base) {
		return "", fmt.Errorf("-change %s must be a place from 1 to %d and one of A, C, G and T", change, 3*len(g.codons))
	}
	codon, place := g.codons[(number-1)/3], (number-1)%3
	if codon[place] == base[0] {
		return "", fmt.Errorf("-change %s changes nothing, because this base is there already", change)
	}
	after := put(codon, place, base[0])
	return fmt.Sprintf("The change c.%d%c>%s is in codon %d: %s (%s) becomes %s (%s). It is %s.\n", number, codon[place], base, (number-1)/3+1,
		codon, names[meaning(codon)], after, names[meaning(after)], classNames[classify(codon, after)]), nil
}

// table writes the counts of the classes, with a column for each place of the
// codon.
func (c counts) table(text *strings.Builder) {
	fmt.Fprintln(text, "class     base 1  base 2  base 3     all   share")
	for k, name := range classNames {
		n := c.class(class(k))
		fmt.Fprintf(text, "%-9s %6d  %6d  %6d  %6d  %5.1f%%\n", name, c[k][0], c[k][1], c[k][2], n, 100*float64(n)/float64(c.all()))
	}
	fmt.Fprintf(text, "%-9s %6d  %6d  %6d  %6d\n", "all", c[0][0]+c[1][0]+c[2][0], c[0][1]+c[1][1]+c[2][1], c[0][2]+c[1][2]+c[2][2], c.all())
}

func (c counts) rows(where string) [][]string {
	var rows [][]string
	for k, name := range classNames {
		rows = append(rows, []string{where, name, strconv.Itoa(c[k][0]), strconv.Itoa(c[k][1]), strconv.Itoa(c[k][2]), strconv.Itoa(c.class(class(k)))})
	}
	return rows
}

// study does all the work of the program.
func study(g gene, changes int, transition float64, seed uint64, change string) (result, error) {
	var text strings.Builder
	sense := senseCodons()
	codeCount, geneCount := countAll(sense), countAll(g.codons)
	fmt.Fprintf(&text, "The code: %d codons for amino acids, 9 changes of one base in each, %d changes\n", len(sense), codeCount.all())
	codeCount.table(&text)
	fmt.Fprintf(&text, "\nThe gene: %s\n%d codons before the stop, %d bases, 3 changes of each, %d changes\n", g.name, len(g.codons), 3*len(g.codons), geneCount.all())
	geneCount.table(&text)

	share := expected(g.codons, transition)
	rng := rand.New(rand.NewPCG(seed, 1))
	var hits [3]int
	course := [][]string{{"changes", "silent_share", "missense_share", "nonsense_share"}}
	for n, next := 1, 10; n <= changes; n++ {
		codon, _, after := randomChange(rng, g.codons, transition)
		hits[classify(codon, after)]++
		if n == next || n == changes {
			row := []string{strconv.Itoa(n)}
			for _, k := range hits {
				row = append(row, number(float64(k)/float64(n)))
			}
			course = append(course, row)
			next += max(next/4, 1)
		}
	}
	fmt.Fprintf(&text, "\n%d random changes, each in the healthy gene (seed %d, transitions %g times as likely)\n", changes, seed, transition)
	fmt.Fprintln(&text, "class      count   share   exact share   distance in standard errors")
	random := map[string]any{}
	for k, name := range classNames {
		p, q := float64(hits[k])/float64(changes), share[k]
		distance := 0.0
		if q > 0 && q < 1 {
			distance = (p - q) / math.Sqrt(q*(1-q)/float64(changes))
		}
		fmt.Fprintf(&text, "%-9s %6d  %5.2f%%        %5.2f%%   %+.1f\n", name, hits[k], 100*p, 100*q, distance)
		random[name] = hits[k]
	}
	if change != "" {
		line, err := g.oneChange(change)
		if err != nil {
			return result{}, err
		}
		fmt.Fprint(&text, "\n", line)
	}

	codeRows := [][]string{{"codon", "place", "new_base", "new_codon", "amino_acid", "new_amino_acid", "class"}}
	allChanges(sense, func(codon string, place int, after string) {
		codeRows = append(codeRows, []string{codon, strconv.Itoa(place + 1), after[place : place+1], after,
			names[meaning(codon)], names[meaning(after)], classNames[classify(codon, after)]})
	})
	classRows := append([][]string{{"where", "class", "base_1", "base_2", "base_3", "all"}}, codeCount.rows("code")...)
	return result{
		text:   text.String(),
		tables: map[string][][]string{"code.csv": codeRows, "classes.csv": append(classRows, geneCount.rows("gene")...), "random.csv": course},
		summary: map[string]any{
			"simulated": true, "gene": g.name, "codons": len(g.codons), "changes": changes, "transition": transition, "seed": seed,
			"code":        map[string]int{"silent": codeCount.class(silent), "missense": codeCount.class(missense), "nonsense": codeCount.class(nonsense), "all": codeCount.all()},
			"in_the_gene": map[string]int{"silent": geneCount.class(silent), "missense": geneCount.class(missense), "nonsense": geneCount.class(nonsense), "all": geneCount.all()},
			"random":      random,
		},
	}, nil
}
