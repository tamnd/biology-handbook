package main

import (
	"fmt"
	"math/rand/v2"
)

// drawing prints the rows for the chart of the chapter: the limits 0,
// 20 and so on to 600. It makes the shuffles of shuffledMean, but it
// looks for the open frames once in each text and sorts them by length.
func drawing(dna string, rounds int) error {
	const step, most = 20, 600
	count := func(text string, sums []int) error {
		other, err := reverseComplement(text)
		if err != nil {
			return err
		}
		for _, strand := range []string{text, other} {
			for shift := range 3 {
				for _, f := range openFrames(strand, shift, 0) {
					for k := 0; k < len(sums) && k*step <= f.codons; k++ {
						sums[k]++
					}
				}
			}
		}
		return nil
	}
	real, sums := make([]int, most/step+1), make([]int, most/step+1)
	if err := count(dna, real); err != nil {
		return err
	}
	random := rand.New(rand.NewPCG(8, 1))
	letters := []byte(dna)
	for range rounds {
		random.Shuffle(len(letters), func(i, j int) {
			letters[i], letters[j] = letters[j], letters[i]
		})
		if err := count(string(letters), sums); err != nil {
			return err
		}
	}
	for k, n := range real {
		fmt.Printf("%6d  %6d  %9.3f\n", k*step, n, float64(sums[k])/float64(rounds))
	}
	return nil
}
