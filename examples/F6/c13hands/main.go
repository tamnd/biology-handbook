// The slow search of c13slide, shared between workers.
package main

import (
	"fmt"
	"log"
	"os"
	"time"
)

// region hands
// countFound gives each worker its own share of the words. A worker
// counts in its own box and sends its total through a channel.
func countFound(genome string, words []string, workers int) int {
	totals := make(chan int)
	for k := range workers {
		go func() {
			mine := 0
			for i := k; i < len(words); i += workers {
				if isThere(genome, words[i]) {
					mine++
				}
			}
			totals <- mine // send
		}()
	}
	found := 0
	for range workers {
		found += <-totals // wait for the next total, and take it
	}
	return found
}

// endregion

// isThere looks for a word on both strands.
func isThere(genome, word string) bool {
	return findWord(genome, word) >= 0 ||
		findWord(genome, reverseComplement(word)) >= 0
}

func findWord(genome, word string) int {
	for place := 0; place+len(word) <= len(genome); place++ {
		i := 0
		for i < len(word) && genome[place+i] == word[i] {
			i++
		}
		if i == len(word) {
			return place
		}
	}
	return -1
}

func main() {
	log.SetFlags(0) // messages without the time of day
	genome, words, err := readFiles(os.Args[1], os.Args[2])
	if err != nil {
		log.Fatal(err)
	}
	// region main
	for _, workers := range []int{1, 2, 4, 8} {
		best, found := time.Hour, 0
		for range 40 { // keep the shortest of 40 runs
			start := time.Now()
			found = countFound(genome, words, workers)
			best = min(best, time.Since(start))
		}
		best = best.Round(time.Millisecond)
		fmt.Println(workers, "workers,", found, "found,", best)
	}
	// endregion
}
