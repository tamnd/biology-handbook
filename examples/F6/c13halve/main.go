// The same search as c13slide, with a list of the words of the
// genome in the order of the alphabet.
package main

import (
	"fmt"
	"log"
	"os"
	"slices"
)

// region halve
// findSorted looks for a word in a list that stands in order.
func findSorted(list []string, word string) (ok bool, looks int) {
	low, high := 0, len(list) // the word can only be in this part
	for low < high {
		middle := (low + high) / 2
		looks++
		if list[middle] == word {
			return true, looks
		}
		if list[middle] < word {
			low = middle + 1 // go on in the upper half
		} else {
			high = middle // go on in the lower half
		}
	}
	return false, looks
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	genome, words, err := readFiles(os.Args[1], os.Args[2])
	if err != nil {
		log.Fatal(err)
	}
	// region main
	var list []string
	for place := 0; place+25 <= len(genome); place++ {
		list = append(list, genome[place:place+25])
	}
	slices.Sort(list)
	found, sum, most := 0, 0, 0
	for _, word := range words {
		there, looks := findSorted(list, word)
		sum, most = sum+looks, max(most, looks)
		if !there {
			there, looks = findSorted(list, reverseComplement(word))
			sum, most = sum+looks, max(most, looks)
		}
		if there {
			found++
		}
	}
	fmt.Println(found, "of", len(words), "words found")
	fmt.Println(len(list), "words in the list,", sum, "looks")
	fmt.Println("at most", most, "looks for one word")
	// endregion
}
