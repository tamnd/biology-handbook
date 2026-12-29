package seq

import (
	"math"
	"math/rand/v2"
	"os"
	"strings"
	"testing"
)

// The 64 codons are all different. 61 of them stand for one of 20 amino acids,
// and 3 are stops: TAA, TAG and TGA.
func TestSixtyFourCodons(t *testing.T) {
	codonsFor := map[byte][]string{}
	seen := map[string]bool{}
	for _, codon := range Codons() {
		aminoAcid, ok := Meaning(codon)
		if !ok || seen[codon] {
			t.Errorf("%s has no meaning, or it comes twice", codon)
		}
		seen[codon] = true
		codonsFor[aminoAcid] = append(codonsFor[aminoAcid], codon)
	}
	stops := strings.Join(codonsFor[Stop], " ")
	if len(seen) != 64 || len(codonsFor) != 21 || stops != "TAA TAG TGA" {
		t.Errorf("%d codons, %d meanings, stops %s", len(seen), len(codonsFor), stops)
	}
	// How many amino acids have 1, 2, 3, 4 or 6 codons. The numbers are known:
	// 2, 9, 1, 5 and 3 amino acids, 20 in all, with 61 codons.
	sizes := map[int]int{}
	for aminoAcid, codons := range codonsFor {
		if aminoAcid != Stop {
			sizes[len(codons)]++
		}
	}
	for size, want := range map[int]int{1: 2, 2: 9, 3: 1, 4: 5, 6: 3} {
		if sizes[size] != want {
			t.Errorf("%d amino acids have %d codons, want %d", sizes[size], size, want)
		}
	}
	// M and W are the two with one codon.
	if codonsFor['M'][0] != "ATG" || codonsFor['W'][0] != "TGG" {
		t.Errorf("M is %v and W is %v", codonsFor['M'], codonsFor['W'])
	}
}

// Each strand of 0 to 6 letters is tried, 5,461 in all, and then 200 random
// ones of many lengths.
func TestReverseComplementTwice(t *testing.T) {
	strands := []string{""}
	for i := 0; len(strands[i]) < 6; i++ {
		for _, letter := range order {
			strands = append(strands, strands[i]+string(letter))
		}
	}
	if len(strands) != 5461 {
		t.Fatalf("%d strands, want 5461", len(strands))
	}
	dice := rand.New(rand.NewPCG(1, 1))
	for range 200 {
		strands = append(strands, Random(dice, dice.IntN(300), 50))
	}
	for _, strand := range strands {
		once, err := ReverseComplement(strand)
		if err != nil {
			t.Fatal(err)
		}
		twice, err := ReverseComplement(once)
		if err != nil || twice != strand {
			t.Errorf("%s came back as %s, %v", strand, twice, err)
		}
	}
	if got, _ := ReverseComplement("ATGC"); got != "GCAT" {
		t.Errorf("the other strand of ATGC is %s, want GCAT", got)
	}
}

func TestWrongLetters(t *testing.T) {
	if _, err := ReverseComplement("ACNT"); err == nil {
		t.Error("no error for a letter with no partner")
	}
	if _, err := Translate("ATGANA"); err == nil {
		t.Error("no error for a codon with the letter N")
	}
	if got, err := Translate("ATGTAACC"); err != nil || got != "M*" {
		t.Errorf("got %s, %v, want M*", got, err)
	}
}

func TestReadFasta(t *testing.T) {
	got, err := ReadFasta(strings.NewReader(">one\nATG\ngct\n\n>two\nTTT\n"))
	if err != nil || len(got) != 2 || got[0] != (Record{"one", "ATGGCT"}) || got[1] != (Record{"two", "TTT"}) {
		t.Errorf("got %v, %v", got, err)
	}
	for _, bad := range []string{"", "ATG\n"} {
		if _, err := ReadFasta(strings.NewReader(bad)); err == nil {
			t.Errorf("no error for the file %q", bad)
		}
	}
}

// Phage lambda has 67 open frames with 100 codons or more. The numbers for the
// six ways to read it stand in data/F6/lambda-genome/README.md, where a
// separate program counted them.
func TestLambda(t *testing.T) {
	file, err := os.Open("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	defer file.Close()
	records, err := ReadFasta(file)
	if err != nil {
		t.Fatal(err)
	}
	strand := records[0].DNA
	if len(strand) != 48502 {
		t.Fatalf("%d letters, want 48502", len(strand))
	}
	other, err := ReverseComplement(strand)
	if err != nil {
		t.Fatal(err)
	}
	longest := 0
	for i, want := range []int{9, 14, 14, 13, 5, 12} {
		frames := OpenFrames([]string{strand, other}[i/3], i%3, 100)
		if len(frames) != want {
			t.Errorf("way %d: %d open frames, want %d", i+1, len(frames), want)
		}
		for _, frame := range frames {
			longest = max(longest, frame.Codons)
		}
	}
	if longest != 1132 {
		t.Errorf("the longest has %d codons, want 1132", longest)
	}
}

// A stop, then ATG GCT ATG and a stop, then an ATG with no stop after it.
func TestOpenFrames(t *testing.T) {
	const strand = "TAAATGGCTATGTGAATGGCT"
	got := OpenFrames(strand, 0, 1)
	if len(got) != 1 || got[0] != (OpenFrame{Start: 3, Codons: 3}) {
		t.Errorf("got %v", got)
	}
	if got := OpenFrames(strand, 0, 4); len(got) != 0 {
		t.Errorf("a frame of 3 codons passed as 4: %v", got)
	}
}

// Of 100,000 letters with gc = 30, the shares of A, C, G and T are 0.35, 0.15,
// 0.15 and 0.35. Each may be off by 4 standard errors, at most 0.006.
func TestRandom(t *testing.T) {
	const letters = 100000
	strand := Random(rand.New(rand.NewPCG(2, 1)), letters, 30)
	for letter, want := range map[string]float64{"A": 0.35, "C": 0.15, "G": 0.15, "T": 0.35} {
		got := float64(strings.Count(strand, letter)) / letters
		if math.Abs(got-want) > 4*math.Sqrt(want*(1-want)/letters) {
			t.Errorf("the share of %s is %.4f, want %.2f", letter, got, want)
		}
	}
}
