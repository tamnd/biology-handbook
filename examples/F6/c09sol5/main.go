// The mean chance that a letter of the file is wrong, as a score.
package main

import (
	"fmt"
	"log"
	"math"
	"os"
)

// region back
// scoreOf turns a chance back into a Phred score.
func scoreOf(chance float64) float64 {
	return -10 * math.Log10(chance)
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	sum, letters := 0.0, 0
	for _, r := range reads {
		sum += wrongLetters(r.scores)
		letters += len(r.letters)
	}
	fmt.Printf("score of the mean chance: %.1f\n",
		scoreOf(sum/float64(letters)))
}
