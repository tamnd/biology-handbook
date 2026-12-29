// How long must a word be to have one place in the genome?
package main

import (
	"fmt"
	"log"
	"os"
)

// region count
// countWords tells how many different words a genome holds, and how
// many of them stand at one place only.
func countWords(genome string, length int) (words, once int) {
	times := map[string]int{}
	for place := 0; place+length <= len(genome); place++ {
		times[genome[place:place+length]]++
	}
	for _, n := range times {
		if n == 1 {
			once++
		}
	}
	return len(times), once
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	genome, _, err := readFiles(os.Args[1], os.Args[2])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("length  words  at one place")
	for _, length := range []int{4, 6, 8, 10, 12, 16, 25} {
		words, once := countWords(genome, length)
		fmt.Printf("%6d %6d %6d\n", length, words, once)
	}
}
