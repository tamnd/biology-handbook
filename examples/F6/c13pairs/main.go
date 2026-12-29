// Which reads are the same, letter for letter? Two methods.
package main

import (
	"fmt"
	"log"
	"os"
)

// region pairs
// samePairs compares each read with each read before it.
func samePairs(reads []string) (same, steps int) {
	for i := range reads {
		for j := range i { // j takes the values 0 to i-1
			steps++
			if reads[i] == reads[j] {
				same++
			}
		}
	}
	return same, steps
}

// endregion

// region map
// samePairsMap asks a map how often the read came before.
func samePairsMap(reads []string) (same, steps int) {
	seen := map[string]int{}
	for _, read := range reads {
		steps++
		same += seen[read]
		seen[read]++
	}
	return same, steps
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readReads(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region main
	for _, n := range []int{125, 250, 500, 1000} {
		same, steps := samePairs(reads[:n])
		fmt.Printf("%4d reads %6d pairs, %d the same\n", n, steps, same)
	}
	// endregion
	same, steps := samePairsMap(reads)
	fmt.Printf("map: %d questions, %d the same\n", steps, same)
}
