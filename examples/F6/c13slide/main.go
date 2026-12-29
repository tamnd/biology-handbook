// Where in the genome of phage lambda does each read stand?
package main

import (
	"fmt"
	"log"
	"os"
	"time"
)

// region find
// findWord slides a word along a genome. It gives the first place
// where all letters fit, counted from 0, or -1 when no place fits.
func findWord(genome, word string) (place, steps int) {
	for place = 0; place+len(word) <= len(genome); place++ {
		i := 0
		for i < len(word) {
			steps++ // one more pair of letters compared
			if genome[place+i] != word[i] {
				break
			}
			i++
		}
		if i == len(word) {
			return place, steps
		}
	}
	return -1, steps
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
	found, steps := 0, 0
	for _, word := range words {
		place, n := findWord(genome, word)
		steps += n
		if place < 0 { // not here: try the other strand
			place, n = findWord(genome, reverseComplement(word))
			steps += n
		}
		if place >= 0 {
			found++
		}
	}
	fmt.Println(found, "of", len(words), "words found")
	fmt.Println(steps, "pairs of letters compared")
	fmt.Println("time:", time.Since(start).Round(time.Millisecond))
	// endregion
}
