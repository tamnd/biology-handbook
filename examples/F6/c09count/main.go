// The reads of a FASTQ file, four lines at a time.
package main

import (
	"bufio"
	"fmt"
	"log"
	"os"
	"strings"
)

// region next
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

// endregion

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

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	letters := 0
	for _, r := range reads {
		letters += len(r.letters)
	}
	fmt.Println(len(reads), "reads")
	fmt.Println(letters, "letters")
}
