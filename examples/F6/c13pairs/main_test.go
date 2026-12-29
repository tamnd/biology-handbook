package main

import "testing"

func TestSamePairs(t *testing.T) {
	reads := []string{"ACG", "TTT", "ACG", "GGA", "ACG", "TTT"}
	same, steps := samePairs(reads)
	if same != 4 || steps != 15 { // three pairs of ACG, one of TTT
		t.Errorf("same %d, steps %d; want 4, 15", same, steps)
	}
	same, steps = samePairsMap(reads)
	if same != 4 || steps != 6 {
		t.Errorf("map: same %d, steps %d; want 4, 6", same, steps)
	}
}

func TestBothMethodsAgree(t *testing.T) {
	reads, err := readReads("../../../data/F6/lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	a, _ := samePairs(reads)
	b, _ := samePairsMap(reads)
	if a != b {
		t.Errorf("pairs %d, map %d", a, b)
	}
}
