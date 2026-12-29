// The work for one word that is not there, in genomes of growing
// length: random letters, the same seed each time.
package main

import (
	"fmt"
	"math/rand/v2"
	"slices"
)

func compared(genome, word string) int {
	steps := 0
	for place := 0; place+len(word) <= len(genome); place++ {
		for i := range word {
			steps++
			if genome[place+i] != word[i] {
				break
			}
		}
	}
	return steps
}

func looks(list []string, word string) int {
	low, high, n := 0, len(list), 0
	for low < high {
		middle := (low + high) / 2
		n++
		if list[middle] < word {
			low = middle + 1
		} else {
			high = middle
		}
	}
	return n
}

func main() {
	fmt.Println("seed 13")
	for _, n := range []int{1000, 10000, 100000, 1000000} {
		dice := rand.New(rand.NewPCG(13, 1))
		letters := make([]byte, n)
		for i := range letters {
			letters[i] = "ACGT"[dice.IntN(4)]
		}
		genome := string(letters)
		var list []string
		for p := 0; p+25 <= n; p++ {
			list = append(list, genome[p:p+25])
		}
		slices.Sort(list)
		sum, most := 0, 0
		for range 20 {
			word := make([]byte, 25)
			for i := range word {
				word[i] = "ACGT"[dice.IntN(4)]
			}
			sum += compared(genome, string(word))
			most = max(most, looks(list, string(word)))
		}
		fmt.Printf("%8d letters %8d compared %3d looks\n", n, sum/20, most)
	}
}
