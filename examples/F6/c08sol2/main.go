package main

import (
	"bufio"
	"fmt"
	"log"
	"os"
	"strings"
)

type sequence struct {
	name    string
	letters string
}

// region read
func readMany(file string) ([]sequence, error) {
	f, err := os.Open(file)
	if err != nil {
		return nil, err
	}
	defer f.Close()

	var all []sequence
	lines := bufio.NewScanner(f)
	for lines.Scan() {
		line := lines.Text()
		if strings.HasPrefix(line, ">") {
			all = append(all, sequence{name: line[1:]})
		} else if len(all) > 0 {
			all[len(all)-1].letters += line
		} else if line != "" {
			return nil, fmt.Errorf("letters before a name")
		}
	}
	return all, lines.Err()
}

// endregion

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give the name of one FASTA file")
	}
	all, err := readMany(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	for _, s := range all {
		fmt.Println(s.name, len(s.letters))
	}
}
