package main

import "testing"

const (
	fasta = "../../../data/F6/lambda-genome/extract/lambda.fasta"
	fastq = "../../../data/F6/lambda-reads/extract/lambda-reads.fastq"
)

func TestJoinSame(t *testing.T) {
	lines, err := readLines(fasta)
	if err != nil {
		t.Fatal(err)
	}
	plus, builder := joinPlus(lines[1:]), joinBuilder(lines[1:])
	if plus != builder || len(plus) != 48502 {
		t.Errorf("%d and %d letters", len(plus), len(builder))
	}
}

// region bench
func BenchmarkJoinPlus(b *testing.B) {
	lines, err := readLines(fasta)
	if err != nil {
		b.Fatal(err)
	}
	for b.Loop() {
		joinPlus(lines[1:])
	}
}

// endregion

func BenchmarkJoinBuilder(b *testing.B) {
	lines, err := readLines(fasta)
	if err != nil {
		b.Fatal(err)
	}
	for b.Loop() {
		joinBuilder(lines[1:])
	}
}

func TestFound(t *testing.T) {
	genome, words, err := readFiles(fasta, fastq)
	if err != nil {
		t.Fatal(err)
	}
	if n := countFound(makeTable(genome, 25), words); n != 835 {
		t.Errorf("%d found, want 835", n)
	}
}
