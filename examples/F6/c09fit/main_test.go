package main

import "testing"

const folder = "../../../data/F6/"

func TestFits(t *testing.T) {
	genome := "AAAA" + "GATTACAGATTACAGATTACACCCG" + "TTTT"
	if !fits("GATTACAGATTACAGATTACACCCG", genome) {
		t.Error("the piece stands in the genome")
	}
	if !fits("CGGGTGTAATCTGTAATCTGTAATC", genome) {
		t.Error("the piece stands on the other strand")
	}
	if fits("GATTACAGATTACAGATTACACCCC", genome) {
		t.Error("one letter is wrong")
	}
	if fits("GATT", genome) {
		t.Error("the piece is too short for the test")
	}
}

// The README of the data counts 835 reads whose letters 21 to 45
// stand in the genome.
func TestCountOfTheREADME(t *testing.T) {
	reads, err := readFASTQ(
		folder + "lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	genome, err := readFASTA(
		folder + "lambda-genome/extract/lambda.fasta")
	if err != nil {
		t.Fatal(err)
	}
	if len(genome) != 48502 {
		t.Fatalf("%d letters, want 48502", len(genome))
	}
	count := 0
	for _, r := range reads {
		if fits(r.letters[20:45], genome) {
			count++
		}
	}
	if count != 835 {
		t.Errorf("%d reads, want 835", count)
	}
}
