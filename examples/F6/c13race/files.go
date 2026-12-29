// The functions of Chapters 8 and 9, written again.
package main

import (
	"bufio"
	"fmt"
	"os"
	"slices"
	"strings"
)

// readFiles gives the genome of a FASTA file, and the word of each
// read of a FASTQ file: its letters 21 to 45.
func readFiles(fasta, fastq string) (genome string, words []string, err error) {
	lines, err := readLines(fasta)
	if err != nil {
		return "", nil, err
	}
	var letters strings.Builder
	for _, line := range lines {
		if !strings.HasPrefix(line, ">") {
			letters.WriteString(line)
		}
	}
	reads, err := readReads(fastq)
	if err != nil {
		return "", nil, err
	}
	for _, read := range reads {
		if len(read) < 45 {
			return "", nil, fmt.Errorf("read too short: %q", read)
		}
		words = append(words, read[20:45])
	}
	return letters.String(), words, nil
}

// readReads gives the letters of each read of a FASTQ file.
func readReads(fastq string) ([]string, error) {
	lines, err := readLines(fastq)
	if err != nil {
		return nil, err
	}
	if len(lines)%4 != 0 {
		return nil, fmt.Errorf("%s: %d lines, not a multiple of 4", fastq, len(lines))
	}
	var reads []string
	for i := 1; i < len(lines); i += 4 {
		reads = append(reads, lines[i])
	}
	return reads, nil
}

func readLines(name string) ([]string, error) {
	f, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	var lines []string
	s := bufio.NewScanner(f)
	for s.Scan() {
		lines = append(lines, s.Text())
	}
	return lines, s.Err()
}

var partner = strings.NewReplacer("A", "T", "C", "G", "G", "C", "T", "A")

// reverseComplement gives the other strand, read from its 5' end.
func reverseComplement(dna string) string {
	letters := []byte(partner.Replace(dna))
	slices.Reverse(letters)
	return string(letters)
}
