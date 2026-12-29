package main

import (
	"strings"
	"testing"
)

// The case that the chapter works by hand.
func TestFindWord(t *testing.T) {
	place, steps := findWord("GATTACAGAT", "ACA")
	if place != 4 || steps != 8 {
		t.Errorf("place %d, steps %d; want 4, 8", place, steps)
	}
	place, _ = findWord("GATTACAGAT", "CCC")
	if place != -1 {
		t.Errorf("place %d; want -1", place)
	}
}

const (
	fasta = "../../../data/F6/lambda-genome/extract/lambda.fasta"
	fastq = "../../../data/F6/lambda-reads/extract/lambda-reads.fastq"
)

// The count of the README of the data set: 835 reads.
func TestReads(t *testing.T) {
	genome, words, err := readFiles(fasta, fastq)
	if err != nil {
		t.Fatal(err)
	}
	found := 0
	for _, w := range words {
		p, _ := findWord(genome, w)
		if want := strings.Index(genome, w); p != want {
			t.Fatalf("%s: place %d, want %d", w, p, want)
		}
		if p < 0 {
			p, _ = findWord(genome, reverseComplement(w))
		}
		if p >= 0 {
			found++
		}
	}
	if len(genome) != 48502 || len(words) != 1000 || found != 835 {
		t.Errorf("%d letters, %d words, %d found", len(genome), len(words), found)
	}
}
