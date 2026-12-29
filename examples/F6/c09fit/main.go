// Do the reads that we keep fit the genome of phage lambda?
package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

// good is the rule of c09keep with the limit 1.
func good(r read) bool {
	return len(r.letters) >= 25 && wrongLetters(r.scores) < 1
}

// outcome says what the rule did with a read, and whether the read
// fits the genome.
type outcome struct {
	kept, fits bool
}

// region fits
// fits says whether the middle 25 letters of a read stand in the
// genome, on one strand or on the other.
func fits(letters, genome string) bool {
	if len(letters) < 25 {
		return false
	}
	start := (len(letters) - 25) / 2
	piece := letters[start : start+25]
	return strings.Contains(genome, piece) ||
		strings.Contains(genome, reverseComplement(piece))
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readFASTQ(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	genome, err := readFASTA(os.Args[2])
	if err != nil {
		log.Fatal(err)
	}
	// region table
	whole := map[outcome]int{}
	cut := map[outcome]int{}
	for _, r := range reads {
		short := cutAdapter(r)
		in := fits(short.letters, genome)
		whole[outcome{good(r), in}]++
		cut[outcome{good(short), in}]++
	}
	fmt.Println("kept    fits    whole reads   adapter cut first")
	for _, o := range []outcome{
		{true, true}, {true, false}, {false, true}, {false, false}} {
		fmt.Printf("%-7t %-7t %11d %19d\n",
			o.kept, o.fits, whole[o], cut[o])
	}
	// endregion
}
