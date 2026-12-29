// All places of a word, not only the first.
package main

import "fmt"

// region places
// findAll gives all places where a word stands, counted from 0.
func findAll(genome, word string) []int {
	var places []int
	for place := 0; place+len(word) <= len(genome); place++ {
		if genome[place:place+len(word)] == word {
			places = append(places, place)
		}
	}
	return places
}

// endregion

func main() {
	fmt.Println(findAll("GATTACAGATATA", "GAT"))
	fmt.Println(findAll("GATTACAGATATA", "ATA"))
	fmt.Println(findAll("GATTACAGATATA", "CCC"))
}
