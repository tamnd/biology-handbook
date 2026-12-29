// The last letter of the reads with and without the adapter.
package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region split
	count := map[bool]int{}
	sum := map[bool]float64{}
	for _, r := range reads {
		hasAdapter := strings.Contains(r.letters, "CTGTCTCTTATA")
		count[hasAdapter]++
		sum[hasAdapter] += float64(r.scores[153]) - 33
	}
	for _, answer := range []bool{false, true} {
		mean := sum[answer] / float64(count[answer])
		fmt.Printf("adapter %-5t  %d reads  last score %.1f\n",
			answer, count[answer], mean)
	}
	// endregion
}
