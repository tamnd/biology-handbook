// Cut the adapter, then cut poor letters from the end.
package main

import (
	"fmt"
	"log"
	"os"
)

func good(r read) bool {
	return len(r.letters) >= 25 && wrongLetters(r.scores) < 1
}

// region trim
// trimEnd cuts letters from the end while their score is below
// the limit.
func trimEnd(r read, limit int) read {
	n := len(r.scores)
	for n > 0 && int(r.scores[n-1])-33 < limit {
		n--
	}
	r.letters = r.letters[:n]
	r.scores = r.scores[:n]
	return r
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	for _, limit := range []int{0, 15, 20, 25, 30} {
		kept, letters := 0, 0
		for _, r := range reads {
			r = trimEnd(cutAdapter(r), limit)
			if good(r) {
				kept++
				letters += len(r.letters)
			}
		}
		fmt.Printf("limit %2d: %d reads, %d letters\n",
			limit, kept, letters)
	}
}
