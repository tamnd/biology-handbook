package main

import (
	"slices"
	"strings"
	"testing"
)

const (
	fasta = "../../../data/F6/lambda-genome/extract/lambda.fasta"
	fastq = "../../../data/F6/lambda-reads/extract/lambda-reads.fastq"
)

func TestFindSorted(t *testing.T) {
	list := []string{"AC", "CA", "CC", "GT", "TA", "TG", "TT"}
	most := 0
	for _, w := range list {
		there, looks := findSorted(list, w)
		if !there {
			t.Errorf("%s not found", w)
		}
		most = max(most, looks)
	}
	if most != 3 {
		t.Errorf("%d looks; want 3", most)
	}
	for _, w := range []string{"AA", "GA", "TC", "TTT"} {
		if there, looks := findSorted(list, w); there || looks > 3 {
			t.Errorf("%s: %t, %d looks", w, there, looks)
		}
	}
	if there, looks := findSorted(nil, "A"); there || looks != 0 {
		t.Error("an empty list has a word")
	}
}

func TestSameAsSlow(t *testing.T) {
	genome, words, err := readFiles(fasta, fastq)
	if err != nil {
		t.Fatal(err)
	}
	var list []string
	for p := 0; p+25 <= len(genome); p++ {
		list = append(list, genome[p:p+25])
	}
	slices.Sort(list)
	for _, w := range words {
		a := strings.Contains(genome, w)
		b, looks := findSorted(list, w)
		if a != b || looks > 16 {
			t.Errorf("%s: genome %t, list %t, %d looks", w, a, b, looks)
		}
	}
}
