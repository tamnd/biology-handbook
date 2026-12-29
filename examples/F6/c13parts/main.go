// Which part of the search takes the time?
package main

import (
	"fmt"
	"log"
	"os"
	"strings"
	"time"
)

// region join
// joinPlus puts the lines of a genome together with +=.
func joinPlus(lines []string) string {
	genome := ""
	for _, line := range lines {
		genome += line // a new text, as long as all lines so far
	}
	return genome
}

// joinBuilder does the same with a strings.Builder.
func joinBuilder(lines []string) string {
	var genome strings.Builder
	for _, line := range lines {
		genome.WriteString(line)
	}
	return genome.String()
}

// endregion

func makeTable(genome string, length int) map[string]int {
	table := map[string]int{}
	for place := 0; place+length <= len(genome); place++ {
		word := genome[place : place+length]
		if _, there := table[word]; !there {
			table[word] = place
		}
	}
	return table
}

func countFound(table map[string]int, words []string) int {
	found := 0
	for _, word := range words {
		_, there := table[word]
		if !there {
			_, there = table[reverseComplement(word)]
		}
		if there {
			found++
		}
	}
	return found
}

func main() {
	log.SetFlags(0) // messages without the time of day
	start := time.Now()
	lines, err := readLines(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	reads, err := readReads(os.Args[2])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("read the files:", time.Since(start))

	// region part
	start = time.Now()
	genome := joinPlus(lines[1:]) // without the line of the name
	fmt.Println("join the lines:", time.Since(start))
	// endregion

	start = time.Now()
	table := makeTable(genome, 25)
	fmt.Println("make the table:", time.Since(start))

	start = time.Now()
	found := countFound(table, cutWords(reads))
	fmt.Println("look up the words:", time.Since(start))
	fmt.Println(found, "of", len(reads), "words found")
}

func cutWords(reads []string) []string {
	var words []string
	for _, read := range reads {
		words = append(words, read[20:45])
	}
	return words
}
