// The mean score and the mean chance at each place of the read.
package main

import (
	"fmt"
	"log"
	"math"
	"os"
)

const readLength = 154

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region along
	scoreSum := make([]float64, readLength)
	chanceSum := make([]float64, readLength)
	for _, r := range reads {
		for i, sign := range r.scores {
			score := float64(sign) - 33
			scoreSum[i] += score
			chanceSum[i] += math.Pow(10, -score/10)
		}
	}
	n := float64(len(reads))
	for _, letter := range []int{1, 10, 50, 100, 125, 150, 154} {
		i := letter - 1 // the boxes are counted from 0
		fmt.Printf("letter %3d  score %.1f  chance %.4f\n",
			letter, scoreSum[i]/n, chanceSum[i]/n)
	}
	// endregion
}
