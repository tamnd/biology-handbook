// The same search as c13slide, with a table of the words of the
// genome.
package main

import (
	"fmt"
	"log"
	"os"
	"time"
)

// region table
// makeTable notes for each word of a genome the first place where
// it stands, counted from 0. All words have the same length.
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

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	genome, words, err := readFiles(os.Args[1], os.Args[2])
	if err != nil {
		log.Fatal(err)
	}
	// region main
	start := time.Now()
	table := makeTable(genome, 25)
	built := time.Since(start)
	found, questions := 0, 0
	for _, word := range words {
		_, there := table[word]
		questions++
		if !there {
			_, there = table[reverseComplement(word)]
			questions++
		}
		if there {
			found++
		}
	}
	fmt.Println(found, "of", len(words), "words found")
	fmt.Println(len(table), "words in the table,", questions, "questions")
	fmt.Println("table made after", built.Round(time.Microsecond))
	fmt.Println("all done after", time.Since(start).Round(time.Microsecond))
	// endregion
}
