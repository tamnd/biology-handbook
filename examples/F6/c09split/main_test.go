package main

import (
	"strings"
	"testing"
)

func TestReadsWithAdapter(t *testing.T) {
	reads, err := readFASTQ(
		"../../../data/F6/lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	count := 0
	for _, r := range reads {
		if strings.Contains(r.letters, "CTGTCTCTTATA") {
			count++
		}
	}
	if count != 595 {
		t.Errorf("%d reads, want 595", count)
	}
}
