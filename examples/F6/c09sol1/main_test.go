package main

import "testing"

func TestWholeReads(t *testing.T) {
	reads, err := readFASTQ(
		"../../../data/F6/lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	whole := 0
	for _, r := range reads {
		if good(r) {
			whole += len(r.letters)
		}
	}
	if whole != 768*154 {
		t.Errorf("%d letters, want %d", whole, 768*154)
	}
}
