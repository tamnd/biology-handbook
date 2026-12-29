package main

import (
	"bufio"
	"strings"
	"testing"
)

func TestReadFASTQ(t *testing.T) {
	reads, err := readFASTQ(
		"../../../data/F6/lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	if len(reads) != 1000 {
		t.Errorf("%d reads, want 1000", len(reads))
	}
	if len(reads[13].letters) != 154 {
		t.Errorf("%d letters, want 154", len(reads[13].letters))
	}
}

func TestBrokenReads(t *testing.T) {
	for _, text := range []string{
		"@a\nACGT\n+\nIII\n", // a sign is missing
		"@a\nACGT\n+\n",      // a line is missing
		"a\nACGT\n+\nIIII\n", // the name has no @
	} {
		lines := bufio.NewScanner(strings.NewReader(text))
		if _, _, err := nextRead(lines); err == nil {
			t.Errorf("no error for %q", text)
		}
	}
}
