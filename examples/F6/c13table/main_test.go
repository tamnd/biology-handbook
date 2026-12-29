package main

import (
	"strings"
	"testing"
)

const (
	fasta = "../../../data/F6/lambda-genome/extract/lambda.fasta"
	fastq = "../../../data/F6/lambda-reads/extract/lambda-reads.fastq"
)

func TestMakeTable(t *testing.T) {
	table := makeTable("GATTACAGAT", 3)
	if len(table) != 7 || table["ACA"] != 4 || table["GAT"] != 0 {
		t.Errorf("got %v", table)
	}
}

// The slow way is the known answer of the fast way.
func TestSameAsSlow(t *testing.T) {
	genome, words, err := readFiles(fasta, fastq)
	if err != nil {
		t.Fatal(err)
	}
	// region same
	table := makeTable(genome, 25)
	for _, word := range words {
		place, there := table[word]
		if !there {
			place = -1
		}
		if want := strings.Index(genome, word); place != want {
			t.Errorf("%s: place %d, want %d", word, place, want)
		}
	}
	// endregion
}
