package main

import "testing"

func TestCutAdapter(t *testing.T) {
	got := cutAdapter(read{
		letters: "GATTACA" + adapter + "CC",
		scores:  "ABCDEFG" + "HHHHHHHHHHHH" + "--",
	})
	if got.letters != "GATTACA" || got.scores != "ABCDEFG" {
		t.Errorf("got %+v", got)
	}
	same := read{letters: "GATTACA", scores: "ABCDEFG"}
	if cutAdapter(same) != same {
		t.Error("a read without the adapter was changed")
	}
}

func TestKeptReads(t *testing.T) {
	reads, err := readFASTQ(
		"../../../data/F6/lambda-reads/extract/lambda-reads.fastq")
	if err != nil {
		t.Fatal(err)
	}
	whole := 0
	for _, r := range reads {
		if good(r, 1) {
			whole++
		}
	}
	if whole != 768 {
		t.Errorf("%d reads, want 768 as in the README", whole)
	}
}
