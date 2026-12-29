package main

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestReadFastaSmall(t *testing.T) {
	file := filepath.Join(t.TempDir(), "small.fasta")
	text := ">two lines of letters\nATGC\nGA\n"
	if err := os.WriteFile(file, []byte(text), 0o644); err != nil {
		t.Fatal(err)
	}
	name, dna, err := readFasta(file)
	if name != "two lines of letters" || dna != "ATGCGA" || err != nil {
		t.Errorf("got %q, %q, %v", name, dna, err)
	}
}

func TestReadFastaLongLine(t *testing.T) {
	file := filepath.Join(t.TempDir(), "long.fasta")
	text := ">one long line\n" + strings.Repeat("ACGT", 25000) + "\n"
	if err := os.WriteFile(file, []byte(text), 0o644); err != nil {
		t.Fatal(err)
	}
	if _, dna, err := readFasta(file); err == nil || dna != "" {
		t.Errorf("a line of 100000 letters gave no error")
	}
}

func TestLambda(t *testing.T) {
	_, dna, err := readFasta("../../../data/F6/lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	if len(dna) != 48502 || strings.Count(dna, "A") != 12334 {
		t.Errorf("%d letters, %d A", len(dna), strings.Count(dna, "A"))
	}
}
