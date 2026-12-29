package main

import (
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/tamnd/biology-handbook/sims/lib/seq"
)

// The protein Cro of phage lambda, 66 amino acids, as UniProt gives it in the
// entry P03040.
const cro = "MEQRITLKDYAMRFGQTKTAKDLGVYQSAINKAIHAGRKIFLTINADGSVYAEEVKPFPSNKKTTA"

const lambdaFile = "../../../data/F6/lambda-genome/extract/lambda.fasta"

func gene(t *testing.T) string {
	t.Helper()
	record, err := readStrand("")
	if err != nil {
		t.Fatal(err)
	}
	return record.DNA
}

// The gene gives the protein of UniProt and then one stop.
func TestKnownProtein(t *testing.T) {
	readings, err := sixReadings(gene(t))
	if err != nil {
		t.Fatal(err)
	}
	if got := readings[0].protein; got != cro+"*" {
		t.Errorf("got %s, want %s*", got, cro)
	}
}

// The gene that is built in is the piece 38,041 to 38,241 of the genome.
func TestGeneIsInTheGenome(t *testing.T) {
	genome, err := readStrand(lambdaFile)
	if err != nil {
		t.Fatal(err)
	}
	piece, err := cut(genome.DNA, 38041, 201)
	if err != nil || piece != gene(t) {
		t.Errorf("the piece of the genome is %s, %v", piece, err)
	}
}

// 64 codons are 61 for amino acids and 3 stops, and 64 codons cannot have 21
// meanings without two codons that share one.
func TestCodeTable(t *testing.T) {
	table := codeTable(countCodons(gene(t)))
	if table.codons != 64 || table.stops != 3 || table.aminoAcids != 20 {
		t.Errorf("%d codons, %d stops, %d amino acids", table.codons, table.stops, table.aminoAcids)
	}
	if len(table.rows) != 65 {
		t.Errorf("%d rows, want 65", len(table.rows))
	}
	total := 0
	for _, times := range countCodons(gene(t)) {
		total += times
	}
	if total != 67 {
		t.Errorf("%d codons in the gene, want 67", total)
	}
}

func TestBackAgain(t *testing.T) {
	if back, err := backAgain(gene(t)); !back || err != nil {
		t.Errorf("the other strand of the other strand is another strand: %v", err)
	}
}

// Each codon has nine neighbours that differ in one letter. From the 61 codons
// for amino acids this gives 549 changes. By the known count, 134 keep the amino
// acid, 392 give another one and 23 give a stop.
func TestAllChangesOfOneLetter(t *testing.T) {
	same, another, stop := 0, 0, 0
	for _, codon := range seq.Codons() {
		old, _ := seq.Meaning(codon)
		if old == seq.Stop {
			continue
		}
		for _, change := range []string{"1A", "1C", "1G", "1T", "2A", "2C", "2G", "2T", "3A", "3C", "3G", "3T"} {
			after, err := changeLetter(codon, change)
			if err != nil {
				t.Fatal(err)
			}
			if after == codon {
				continue
			}
			switch meaning, _ := seq.Meaning(after); meaning {
			case old:
				same++
			case seq.Stop:
				stop++
			default:
				another++
			}
		}
	}
	if same != 134 || another != 392 || stop != 23 {
		t.Errorf("same %d, another %d, stop %d, want 134, 392 and 23", same, another, stop)
	}
}

// One letter that changes can touch one amino acid only. One letter that is
// lost moves all the codons after it.
func TestChangeAndLoss(t *testing.T) {
	strand := gene(t)
	for place := range strand {
		for _, letter := range []byte("ACGT") {
			changed := strand[:place] + string(letter) + strand[place+1:]
			protein, err := seq.Translate(changed)
			if err != nil {
				t.Fatal(err)
			}
			for i := range protein {
				if i != place/3 && protein[i] != (cro + "*")[i] {
					t.Fatalf("letter %d: amino acid %d changed too", place+1, i+1)
				}
			}
		}
	}
	shorter, err := loseLetter(strand, 1)
	if err != nil {
		t.Fatal(err)
	}
	readings, err := sixReadings(strand)
	if err != nil {
		t.Fatal(err)
	}
	if protein, _ := seq.Translate(shorter); protein != readings[1].protein {
		t.Error("a strand without its first letter is not read like shift 1")
	}
}

func TestOutput(t *testing.T) {
	var screen strings.Builder
	folder := t.TempDir()
	if err := run([]string{"-out", folder}, &screen); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"result.txt", "codons.csv", "readings.csv", "summary.json"} {
		if _, err := os.Stat(filepath.Join(folder, name)); err != nil {
			t.Error(err)
		}
	}
	if !strings.Contains(screen.String(), "64 codons: 61 for 20 amino acids, and 3 stops") {
		t.Error("the counts of the codons are not on the screen")
	}
}

func TestBadFlags(t *testing.T) {
	var screen strings.Builder
	for _, args := range [][]string{{"-change", "12N"}, {"-change", "A"}, {"-change", "300A"}, {"-change", "1A"}, {"-lose", "202"},
		{"-lose", "-1"}, {"-from", "0"}, {"-from", "200"}, {"-letters", "500"}, {"-file", "no-such-file"}} {
		if err := run(args, &screen); err == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
