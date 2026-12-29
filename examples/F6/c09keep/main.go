// How many reads a rule keeps, before and after the adapter is cut.
package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

// region cut
const adapter = "CTGTCTCTTATA"

// cutAdapter gives the part of the read before the adapter.
func cutAdapter(r read) read {
	place := strings.Index(r.letters, adapter)
	if place < 0 {
		return r // this read has no adapter
	}
	r.letters = r.letters[:place]
	r.scores = r.scores[:place]
	return r
}

// good is our rule: at least 25 letters, and fewer wrong letters
// to expect than the limit.
func good(r read, limit float64) bool {
	return len(r.letters) >= 25 && wrongLetters(r.scores) < limit
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region table
	fmt.Println("limit   whole reads   adapter cut first")
	for _, limit := range []float64{0.5, 1, 2} {
		whole, cut := 0, 0
		for _, r := range reads {
			if good(r, limit) {
				whole++
			}
			if good(cutAdapter(r), limit) {
				cut++
			}
		}
		fmt.Printf("%5.1f %13d %19d\n", limit, whole, cut)
	}
	// endregion
}
