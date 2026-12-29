package main

import (
	"slices"
	"strconv"
)

// The sequences of two proteins of baker's yeast, Saccharomyces cerevisiae, from
// UniProt (CC BY 4.0), read on 29 December 2026.

// hsp104 is the heat shock protein 104, P31539, 908 amino acids.
const hsp104 = "MNDQTQFTERALTILTLAQKLASDHQHPQLQPIHILAAFIETPEDGSVPYLQNLIEKGRYDYDLFKKVVNRNLVRIPQQQ" +
	"PAPAEITPSYALGKVLQDAAKIQKQQKDSFIAQDHILFALFNDSSIQQIFKEAQVDIEAIKQQALELRGNTRIDSRGADT" +
	"NTPLEYLSKYAIDMTEQARQGKLDPVIGREEEIRSTIRVLARRIKSNPCLIGEPGIGKTAIIEGVAQRIIDDDVPTILQG" +
	"AKLFSLDLAALTAGAKYKGDFEERFKGVLKEIEESKTLIVLFIDEIHMLMGNGKDDAANILKPALSRGQLKVIGATTNNE" +
	"YRSIVEKDGAFERRFQKIEVAEPSVRQTVAILRGLQPKYEIHHGVRILDSALVTAAQLAKRYLPYRRLPDSALDLVDISC" +
	"AGVAVARDSKPEELDSKERQLQLIQVEIKALERDEDADSTTKDRLKLARQKEASLQEELEPLRQRYNEEKHGHEELTQAK" +
	"KKLDELENKALDAERRYDTATAADLRYFAIPDIKKQIEKLEDQVAEEERRAGANSMIQNVVDSDTISETAARLTGIPVKK" +
	"LSESENEKLIHMERDLSSEVVGQMDAIKAVSNAVRLSRSGLANPRQPASFLFLGLSGSGKTELAKKVAGFLFNDEDMMIR" +
	"VDCSELSEKYAVSKLLGTTAGYVGYDEGGFLTNQLQYKPYSVLLFDEVEKAHPDVLTVMLQMLDDGRITSGQGKTIDCSN" +
	"CIVIMTSNLGAEFINSQQGSKIQESTKNLVMGAVRQHFRPEFLNRISSIVIFNKLSRKAIHKIVDIRLKEIEERFEQNDK" +
	"HYKLNLTQEAKDFLAKYGYSDDMGARPLNRLIQNEILNKLALRILKNEIKDKETVNVVLKKGKSRDENVPEEAEECLEVL" +
	"PNHEATIGADTLGDDDNEDSMEIDDDLD"

// pgk1 is the phosphoglycerate kinase, P00560, 416 amino acids.
const pgk1 = "MSLSSKLSVQDLDLKDKRVFIRVDFNVPLDGKKITSNQRIVAALPTIKYVLEHHPRYVVLASHLGRPNGERNEKYSLAPV" +
	"AKELQSLLGKDVTFLNDCVGPEVEAAVKASAPGSVILLENLRYHIEEEGSRKVDGQKVKASKEDVQKFRHELSSLADVYI" +
	"NDAFGTAHRAHSSMVGFDLPQRAAGFLLEKELKYFGKALENPTRPFLAILGGAKVADKIQLIDNLLDKVDSIIIGGGMAF" +
	"TFKKVLENTEIGDSIFDKAGAEIVPKLMEKAKAKGVEVVLPVDFIIADAFSADANTKTVTDKEGIPAGWQGLDNGPESRK" +
	"LFAATVAKAKTIVWNGPPGVFEFEKFAAGTKALLDEVVKSSAAGNTVIIGGGDTATVAKKYGVTDKISHVSTGGGASLEL" +
	"LEGKELPGVAFLSEKK"

// residue holds the mass of each amino acid in a chain, in Da, for the most
// common isotopes. L and I have the same mass.
var residue = map[rune]float64{
	'G': 57.02146, 'A': 71.03711, 'S': 87.03203, 'P': 97.05276, 'V': 99.06841, 'T': 101.04768, 'C': 103.00919,
	'L': 113.08406, 'I': 113.08406, 'N': 114.04293, 'D': 115.02694, 'Q': 128.05858, 'K': 128.09496, 'E': 129.04259,
	'M': 131.04049, 'H': 137.05891, 'F': 147.06841, 'R': 156.10111, 'Y': 163.06333, 'W': 186.07931,
}

const (
	water  = 18.01056
	proton = 1.00728
)

// peptide is one entry of the list with the masses of its pieces.
type peptide struct {
	protein  string
	letters  string
	reversed bool
	pieces   []float64 // b1, b2, ... and then y1, y2, ..., each with one charge
	sorted   []float64 // the same in order of mass
}

func newPeptide(protein, letters string, reversed bool) peptide {
	p := peptide{protein: protein, letters: letters, reversed: reversed}
	b, y := proton, water+proton
	for _, a := range letters[:len(letters)-1] {
		b += residue[a]
		p.pieces = append(p.pieces, b)
	}
	for i := len(letters) - 1; i > 0; i-- {
		y += residue[rune(letters[i])]
		p.pieces = append(p.pieces, y)
	}
	p.sorted = slices.Sorted(slices.Values(p.pieces))
	return p
}

// pieceName is b3 for the front piece of three amino acids and y3 for the back
// piece of three.
func (p peptide) pieceName(i int) string {
	if n := len(p.letters) - 1; i >= n {
		return "y" + strconv.Itoa(i-n+1)
	}
	return "b" + strconv.Itoa(i+1)
}

// mass is the mass of the whole peptide with no charge.
func (p peptide) mass() float64 {
	m := water
	for _, a := range p.letters {
		m += residue[a]
	}
	return m
}

// cut cuts a sequence after each K and R that has no P behind it.
func cut(sequence string) []string {
	parts := []string{}
	start := 0
	for i := range sequence {
		last := i == len(sequence)-1
		if last || (sequence[i] == 'K' || sequence[i] == 'R') && sequence[i+1] != 'P' {
			parts = append(parts, sequence[start:i+1])
			start = i + 1
		}
	}
	return parts
}

// backwards turns the order of the letters round, and the last one stays.
func backwards(letters string) string {
	b := []byte(letters)
	slices.Reverse(b[:len(b)-1])
	return string(b)
}

// database is the list that is searched: the real peptides, and then the
// reversed ones in the same order.
func database() []peptide {
	list := []peptide{}
	for _, protein := range []struct{ name, sequence string }{{"Hsp104", hsp104}, {"Pgk1", pgk1}} {
		for _, letters := range cut(protein.sequence) {
			if len(letters) >= shortest && len(letters) <= longest {
				list = append(list, newPeptide(protein.name, letters, false))
			}
		}
	}
	for _, p := range list[:len(list):len(list)] {
		list = append(list, newPeptide(p.protein, backwards(p.letters), true))
	}
	return list
}
