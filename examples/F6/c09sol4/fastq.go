// The functions of earlier programs of this chapter, written again.
package main

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"strings"
)

// read holds one sequencing read of a FASTQ file.
type read struct {
	name, letters, scores string
}

// nextRead takes the next four lines of the file. The answer false
// means that the file has no more reads.
func nextRead(lines *bufio.Scanner) (read, bool, error) {
	var four []string
	for len(four) < 4 && lines.Scan() {
		four = append(four, lines.Text())
	}
	if len(four) == 0 {
		return read{}, false, lines.Err()
	}
	good := len(four) == 4 && strings.HasPrefix(four[0], "@") &&
		strings.HasPrefix(four[2], "+") &&
		len(four[1]) == len(four[3])
	if !good {
		return read{}, false, fmt.Errorf("broken read: %q", four[0])
	}
	return read{four[0], four[1], four[3]}, true, nil
}

// readFASTQ gives all reads of a file.
func readFASTQ(fileName string) ([]read, error) {
	file, err := os.Open(fileName)
	if err != nil {
		return nil, err
	}
	defer file.Close()
	var reads []read
	lines := bufio.NewScanner(file)
	for {
		r, more, err := nextRead(lines)
		if err != nil {
			return nil, err
		}
		if !more {
			return reads, nil
		}
		reads = append(reads, r)
	}
}

// wrongLetters adds the chances of a wrong letter, one chance for
// each sign of the score line.
func wrongLetters(scores string) float64 {
	sum := 0.0
	for _, sign := range scores {
		score := float64(sign) - 33
		sum += math.Pow(10, -score/10)
	}
	return sum
}

const adapter = "CTGTCTCTTATA"

// cutAdapter gives the part of the read before the adapter.
func cutAdapter(r read) read {
	place := strings.Index(r.letters, adapter)
	if place < 0 {
		return r // this read has no adapter
	}
	r.letters = r.letters[:place]
	r.scores = r.scores[:place]
	return r
}

// reverseComplement gives the other strand from 5' to 3'. It comes
// from Chapter 8.
func reverseComplement(sequence string) string {
	partner := map[byte]byte{'A': 'T', 'C': 'G', 'G': 'C', 'T': 'A'}
	other := make([]byte, len(sequence))
	for i := range len(sequence) {
		other[len(sequence)-1-i] = partner[sequence[i]]
	}
	return string(other)
}

// readFASTA gives the letters of a file with one sequence.
func readFASTA(fileName string) (string, error) {
	text, err := os.ReadFile(fileName)
	if err != nil {
		return "", err
	}
	_, letters, _ := strings.Cut(string(text), "\n")
	return strings.ReplaceAll(letters, "\n", ""), nil
}
