package main

import "testing"

// The file has 1000 reads. This program finds one too many.
func TestOneTooMany(t *testing.T) {
	got, err := countReads(
		"../../../data/F6/lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	if got != 1001 {
		t.Errorf("%d reads, want the wrong number 1001", got)
	}
}
