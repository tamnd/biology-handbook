// WRONG: this program takes the average of the scores first.
package main

import (
	"fmt"
	"log"
	"math"
	"os"
)

// region average
// wrongLetters works with the average score. This is WRONG.
func wrongLetters(scores string) float64 {
	sum := 0.0
	for _, sign := range scores {
		sum += float64(sign) - 33
	}
	average := sum / float64(len(scores))
	return float64(len(scores)) * math.Pow(10, -average/10)
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	all := 0.0
	for _, r := range reads {
		all += wrongLetters(r.scores)
	}
	fmt.Printf("III+       %.4f\n", wrongLetters("III+"))
	fmt.Printf("read 171   %.4f\n", wrongLetters(reads[170].scores))
	fmt.Printf("all reads  %.1f\n", all)
}
