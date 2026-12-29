package main

import (
	"fmt"
	"strconv"
	"strings"

	"github.com/tamnd/biology-handbook/sims/lib/seq"
)

// cut takes a piece out of a strand. The first letter has the number 1. With 0
// letters the piece goes to the end of the strand.
func cut(strand string, from, letters int) (string, error) {
	start := from - 1 // Go counts from 0
	end := start + letters
	if letters == 0 {
		end = len(strand)
	}
	if start < 0 || letters < 0 || end > len(strand) || end-start < 3 {
		return "", fmt.Errorf("-from and -letters must name 3 letters or more of the %d", len(strand))
	}
	return strand[start:end], nil
}

// changeLetter puts another letter in one place. "12A" puts an A at letter 12.
func changeLetter(strand, change string) (string, error) {
	last := len(change) - 1
	place, err := strconv.Atoi(change[:last])
	letter := strings.ToUpper(change[last:])
	if err != nil || place < 1 || place > len(strand) || !strings.Contains("ACGT", letter) {
		return "", fmt.Errorf("-change %s must be a place from 1 to %d and one of A, C, G and T", change, len(strand))
	}
	return strand[:place-1] + letter + strand[place:], nil
}

// loseLetter takes one letter away, so that all later letters move up by one.
func loseLetter(strand string, place int) (string, error) {
	if place < 1 || place > len(strand) {
		return "", fmt.Errorf("-lose must be from 1 to %d", len(strand))
	}
	return strand[:place-1] + strand[place:], nil
}

// A reading is one of the six ways to read the two strands.
type reading struct {
	strand  string // "this" or "other"
	shift   int
	protein string
}

// sixReadings translates both strands with a shift of 0, 1 and 2 letters.
func sixReadings(strand string) ([]reading, error) {
	other, err := seq.ReverseComplement(strand)
	if err != nil {
		return nil, err
	}
	var all []reading
	for shift := range 3 {
		protein, err := seq.Translate(strand[shift:])
		if err != nil {
			return nil, err
		}
		all = append(all, reading{"this", shift, protein})
	}
	for shift := range 3 {
		protein, err := seq.Translate(other[shift:])
		if err != nil {
			return nil, err
		}
		all = append(all, reading{"other", shift, protein})
	}
	return all, nil
}

// countCodons counts how often a strand has each codon, with no shift.
func countCodons(strand string) map[string]int {
	count := make(map[string]int)
	for i := 0; i+3 <= len(strand); i += 3 {
		count[strand[i:i+3]]++
	}
	return count
}

// backAgain says whether the other strand of the other strand is the strand.
func backAgain(strand string) (bool, error) {
	other, err := seq.ReverseComplement(strand)
	if err != nil {
		return false, err
	}
	again, err := seq.ReverseComplement(other)
	return again == strand, err
}

// upToStop gives the protein before its first stop.
func upToStop(protein string) string {
	before, _, _ := strings.Cut(protein, string(seq.Stop))
	return before
}

// study does all the work of the program. Before and after are the strand
// before and after the change of a letter; they are equal with no change.
func study(name, before, after string) (result, error) {
	readings, err := sixReadings(after)
	if err != nil {
		return result{}, err
	}
	back, err := backAgain(after)
	if err != nil {
		return result{}, err
	}

	var text strings.Builder
	fmt.Fprintln(&text, name)
	fmt.Fprintf(&text, "%d letters:", len(after))
	for _, letter := range []string{"A", "C", "G", "T"} {
		fmt.Fprintf(&text, "  %s %d", letter, strings.Count(after, letter))
	}
	fmt.Fprintln(&text)
	if after != before {
		old, err := seq.Translate(before)
		if err != nil {
			return result{}, err
		}
		fmt.Fprintf(&text, "\nBefore the change, amino acids up to the first stop: %d\n", len(upToStop(old)))
		writeLines(&text, old)
		fmt.Fprintf(&text, "After the change, amino acids up to the first stop: %d\n", len(upToStop(readings[0].protein)))
		writeLines(&text, readings[0].protein)
	}

	readingRows := [][]string{{"strand", "shift", "codons", "stops", "protein"}}
	for _, r := range readings {
		stops := strings.Count(r.protein, string(seq.Stop))
		fmt.Fprintf(&text, "\n%s strand, shift %d: %d codons, stops among them: %d\n", r.strand, r.shift, len(r.protein), stops)
		writeLines(&text, r.protein)
		readingRows = append(readingRows, []string{r.strand, strconv.Itoa(r.shift),
			strconv.Itoa(len(r.protein)), strconv.Itoa(stops), r.protein})
	}
	answer := "yes"
	if !back {
		answer = "no"
	}
	fmt.Fprintf(&text, "\nIs the other strand of the other strand the strand again? %s\n", answer)

	table := codeTable(countCodons(after))
	text.WriteString(table.text)
	codonRows := table.rows
	return result{
		text:   text.String(),
		tables: map[string][][]string{"readings.csv": readingRows, "codons.csv": codonRows},
		summary: map[string]any{
			"simulated": true, "name": name, "letters": len(after),
			"codons": table.codons, "codons_for_amino_acids": table.codons - table.stops, "stops": table.stops,
			"amino_acids": table.aminoAcids, "different_codons_used": table.used,
			"protein": upToStop(readings[0].protein), "reverse_complement_twice_is_the_start": back,
		},
	}, nil
}

// writeLines writes a protein in lines of 60 signs.
func writeLines(text *strings.Builder, protein string) {
	for len(protein) > 60 {
		fmt.Fprintln(text, "  "+protein[:60])
		protein = protein[60:]
	}
	fmt.Fprintln(text, "  "+protein)
}

// A codeSummary is the genetic code as a table, with some counts.
type codeSummary struct {
	text                            string
	rows                            [][]string
	codons, stops, aminoAcids, used int
}

// codeTable puts the codons with the same meaning on one line. Count says how
// often the strand has each codon.
func codeTable(count map[string]int) codeSummary {
	s := codeSummary{rows: [][]string{{"codon", "meaning", "times_in_the_strand"}}}
	var meanings []byte // each meaning once, in the order of the table
	codonsFor := make(map[byte][]string)
	for _, codon := range seq.Codons() {
		meaning, _ := seq.Meaning(codon)
		if len(codonsFor[meaning]) == 0 {
			meanings = append(meanings, meaning)
		}
		codonsFor[meaning] = append(codonsFor[meaning], codon)
		s.rows = append(s.rows, []string{codon, string(meaning), strconv.Itoa(count[codon])})
		s.codons++
		if count[codon] > 0 {
			s.used++
		}
	}
	s.stops = len(codonsFor[seq.Stop])
	s.aminoAcids = len(meanings) - 1 // the stop is no amino acid

	var text strings.Builder
	fmt.Fprintf(&text, "\n%d codons: %d for %d amino acids, and %d stops\n", s.codons, s.codons-s.stops, s.aminoAcids, s.stops)
	fmt.Fprintf(&text, "The strand has %d different codons. After each codon: how often it comes.\n", s.used)
	for _, meaning := range meanings {
		fmt.Fprintf(&text, "%c ", meaning)
		for _, codon := range codonsFor[meaning] {
			fmt.Fprintf(&text, "  %s %d", codon, count[codon])
		}
		fmt.Fprintln(&text)
	}
	s.text = text.String()
	return s
}
