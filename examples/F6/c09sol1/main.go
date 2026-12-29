// How many letters does the rule keep?
package main

import (
	"fmt"
	"log"
	"os"
)

func good(r read) bool {
	return len(r.letters) >= 25 && wrongLetters(r.scores) < 1
}

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region letters
	whole, cut := 0, 0
	for _, r := range reads {
		if good(r) {
			whole += len(r.letters)
		}
		short := cutAdapter(r)
		if good(short) {
			cut += len(short.letters)
		}
	}
	fmt.Println(whole, "letters in whole reads")
	fmt.Println(cut, "letters when the adapter is cut first")
	// endregion
}
