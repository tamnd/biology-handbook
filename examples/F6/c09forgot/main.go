// WRONG: the program forgets to take 33 away from the code.
package main

import (
	"fmt"
	"log"
	"math"
	"os"
)

// region forgot
func wrongLetters(scores string) float64 {
	sum := 0.0
	for _, code := range scores {
		sum += math.Pow(10, -float64(code)/10)
	}
	return sum
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	count := 0
	for _, r := range reads {
		if wrongLetters(r.scores) < 1 {
			count++
		}
	}
	fmt.Println(count, "of", len(reads), "reads are good")
}
