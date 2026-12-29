package main

import (
	"bufio"
	"os"
	"strings"
)

// region read
// readFasta reads a file that holds one sequence in FASTA format.
// It gives the name line and all the letters as one text.
func readFasta(file string) (name, dna string, err error) {
	f, err := os.Open(file)
	if err != nil {
		return "", "", err
	}
	defer f.Close()

	var letters strings.Builder
	lines := bufio.NewScanner(f)
	for lines.Scan() {
		line := lines.Text()
		if strings.HasPrefix(line, ">") {
			name = line[1:]
		} else {
			letters.WriteString(line)
		}
	}
	return name, letters.String(), lines.Err()
}

// endregion
