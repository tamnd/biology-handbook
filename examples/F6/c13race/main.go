// WRONG ON PURPOSE: four workers count in one box.
package main

import (
	"fmt"
	"log"
	"os"
	"strings"
	"sync"
)

// region wrong
// countWrong counts G and C with four workers that share one box.
func countWrong(genome string) int {
	total := 0
	quarter := len(genome) / 4
	var group sync.WaitGroup
	for k := range 4 {
		part := genome[k*quarter : (k+1)*quarter]
		group.Go(func() { // start a worker, do not wait for it
			for _, letter := range part {
				if letter == 'G' || letter == 'C' {
					total++ // all four write in this box
				}
			}
		})
	}
	group.Wait() // here the four come together again
	return total
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	lines, err := readLines(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// The genome a thousand times, so that the workers meet.
	genome := strings.Repeat(strings.Join(lines[1:], ""), 1000)
	// region main
	for range 3 {
		fmt.Println(countWrong(genome), "letters G and C")
	}
	// endregion
}
