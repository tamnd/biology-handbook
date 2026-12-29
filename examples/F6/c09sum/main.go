// The wrong letters to expect: the sum of the chances.
package main

import (
	"fmt"
	"log"
	"math"
	"os"
)

// region sum
// wrongLetters adds the chances of a wrong letter, one chance for
// each sign of the score line.
func wrongLetters(scores string) float64 {
	sum := 0.0
	for _, sign := range scores {
		score := float64(sign) - 33
		sum += math.Pow(10, -score/10)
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
	all := 0.0
	for _, r := range reads {
		all += wrongLetters(r.scores)
	}
	fmt.Printf("III+       %.4f\n", wrongLetters("III+"))
	fmt.Printf("read 171   %.4f\n", wrongLetters(reads[170].scores))
	fmt.Printf("all reads  %.1f\n", all)
}
