// Package seq reads DNA as text: FASTA files, the other strand, codons,
// proteins, open frames and random strands.
//
// A strand is a string of the letters A, C, G and T, written from its 5' end.
// A place in a strand is counted from 0, as Go counts. A shift of 0, 1 or 2
// letters gives the three ways to read a strand in groups of three.
//
// The random strands have no memory: each letter is drawn without a look at the
// letters before it. The caller makes the source of random numbers, with a
// fixed seed.
package seq

import (
	"bufio"
	"errors"
	"fmt"
	"io"
	"math/rand/v2"
	"strings"
)

// Stop is the sign in a protein for a codon that ends it.
const Stop = '*'

// The standard genetic code. The codons are in the order TTT, TTC, TTA, TTG,
// TCT and so on to GGG: the third letter changes fastest. Each sign of meanings
// belongs to one codon in this order.
const (
	order    = "TCAG"
	meanings = "FFLLSSSSYY**CC*W" + // codons that start with T
		"LLLLPPPPHHQQRRRR" + // C
		"IIIMTTTTNNKKSSRR" + // A
		"VVVVAAAADDEEGGGG" // G
)

// code is the table from a codon to the letter of its amino acid, or to Stop.
var code = makeCode()

func makeCode() map[string]byte {
	table := make(map[string]byte)
	for i, codon := range Codons() {
		table[codon] = meanings[i]
	}
	return table
}

// Codons gives the 64 codons in the order of the table above.
func Codons() []string {
	var all []string
	for _, first := range order {
		for _, second := range order {
			for _, third := range order {
				all = append(all, string([]rune{first, second, third}))
			}
		}
	}
	return all
}

// Meaning gives the amino acid of a codon as one letter, or Stop. The second
// result is false when the text is not a codon.
func Meaning(codon string) (byte, bool) {
	aminoAcid, ok := code[codon]
	return aminoAcid, ok
}

// Translate reads a strand from its first letter, three letters at a time, and
// gives one sign for each codon. It reads on after a stop. One or two letters
// that are left at the end are no codon, and it leaves them out.
func Translate(dna string) (string, error) {
	var protein strings.Builder
	for i := 0; i+3 <= len(dna); i += 3 {
		aminoAcid, ok := Meaning(dna[i : i+3])
		if !ok {
			return "", fmt.Errorf("letters %d to %d: %q is not a codon", i+1, i+3, dna[i:i+3])
		}
		protein.WriteByte(aminoAcid)
	}
	return protein.String(), nil
}

// partner gives the letter that pairs with each letter.
var partner = map[byte]byte{'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}

// ReverseComplement gives the other strand, read from its own 5' end.
func ReverseComplement(dna string) (string, error) {
	other := make([]byte, len(dna))
	for i := range len(dna) {
		letter, ok := partner[dna[i]]
		if !ok {
			return "", fmt.Errorf("letter %d: %q has no partner", i+1, dna[i])
		}
		other[len(dna)-1-i] = letter
	}
	return string(other), nil
}

// A Record is one sequence of a FASTA file.
type Record struct {
	Name string // the line after the sign >
	DNA  string // all the letters, in capitals
}

// ReadFasta reads all the sequences of a FASTA file.
func ReadFasta(r io.Reader) ([]Record, error) {
	var records []Record
	var letters strings.Builder
	lines := bufio.NewScanner(r)
	for lines.Scan() {
		line := strings.TrimSpace(lines.Text())
		if name, isName := strings.CutPrefix(line, ">"); isName {
			if len(records) > 0 { // the sequence before this one is complete
				records[len(records)-1].DNA = letters.String()
				letters.Reset()
			}
			records = append(records, Record{Name: name})
			continue
		}
		if line != "" && len(records) == 0 {
			return nil, errors.New("the file does not start with a name line")
		}
		letters.WriteString(strings.ToUpper(line))
	}
	if err := lines.Err(); err != nil {
		return nil, err
	}
	if len(records) == 0 {
		return nil, errors.New("the file has no sequence")
	}
	records[len(records)-1].DNA = letters.String()
	return records, nil
}

// An OpenFrame is a piece of a strand from a codon ATG to the next stop.
type OpenFrame struct {
	Start  int // the place of the letter A of ATG, counted from 0
	Codons int // the codons from ATG up to the stop, without the stop
}

// OpenFrames finds the open frames of one strand for one shift (0, 1 or 2) that
// have at least the given number of codons. An open frame starts at the first
// ATG after a stop, or at the first ATG of the strand. A frame with no stop
// before the end of the strand does not count.
func OpenFrames(strand string, shift, least int) []OpenFrame {
	var found []OpenFrame
	start := -1 // -1 means that no frame is open
	for i := shift; i+3 <= len(strand); i += 3 {
		aminoAcid := code[strand[i:i+3]]
		if aminoAcid == 'M' && start < 0 { // ATG is the only codon for M
			start = i
		}
		if aminoAcid == Stop {
			if codons := (i - start) / 3; start >= 0 && codons >= least {
				found = append(found, OpenFrame{Start: start, Codons: codons})
			}
			start = -1
		}
	}
	return found
}

// Random makes a strand by chance. Of 100 letters, gc are G or C on average.
// G is as common as C, and A is as common as T.
func Random(dice *rand.Rand, letters, gc int) string {
	strand := make([]byte, letters)
	for i := range strand {
		pair := "AT"
		if dice.IntN(100) < gc {
			pair = "GC"
		}
		strand[i] = pair[dice.IntN(2)]
	}
	return string(strand)
}
