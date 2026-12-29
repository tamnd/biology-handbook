// WRONG ON PURPOSE: a search by halves that misses some words.
package main

import "fmt"

// region fault
func isInList(list []string, word string) bool {
	low, high := 0, len(list)-1
	for low < high {
		middle := (low + high) / 2
		if list[middle] == word {
			return true
		}
		if list[middle] < word {
			low = middle + 1
		} else {
			high = middle - 1
		}
	}
	return false
}

// endregion

func main() {
	list := []string{"AC", "CA", "CC", "GT", "TA", "TG", "TT"}
	for _, word := range list {
		fmt.Println(word, isInList(list, word))
	}
}
