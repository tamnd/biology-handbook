// What do the reads say about one letter of the genome?
package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

// region after
// after gives the letter behind a landmark, and its score.
func after(landmark string, r read) (letter string, score int) {
	place := strings.Index(r.letters, landmark)
	i := place + len(landmark)
	if place < 0 || i >= len(r.letters) {
		return "", 0 // the read does not show this letter
	}
	return r.letters[i : i+1], int(r.scores[i]) - 33
}

// endregion

// turned gives the read as it looks from the other strand.
func turned(r read) read {
	scores := make([]byte, len(r.scores))
	for i := range len(r.scores) {
		scores[len(scores)-1-i] = r.scores[i]
	}
	return read{r.name, reverseComplement(r.letters), string(scores)}
}

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	landmark := os.Args[2]
	for i, r := range reads {
		strand := "as in the genome file"
		letter, score := after(landmark, r)
		if letter == "" {
			strand = "from the other strand"
			letter, score = after(landmark, turned(r))
		}
		if letter != "" {
			fmt.Printf("read %3d  %s  score %d  %s\n",
				i+1, letter, score, strand)
		}
	}
}
