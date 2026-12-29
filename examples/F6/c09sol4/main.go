// Do the scores keep their promise? Letter by letter against the
// genome.
package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

// place finds where the read begins in the genome, from its letters
// 21 to 45. The answer -1 means that no place was found.
func place(letters, genome string) int {
	if len(letters) < 45 {
		return -1
	}
	at := strings.Index(genome, letters[20:45])
	if at < 20 || at-20+len(letters) > len(genome) {
		return -1
	}
	return at - 20
}

// region differ
// differ counts the letters in which two texts of one length
// differ.
func differ(a, b string) int {
	count := 0
	for i := range len(a) {
		if a[i] != b[i] {
			count++
		}
	}
	return count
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
	other := reverseComplement(genome)
	compared, letters, seen, promised, strange := 0, 0, 0, 0.0, 0
	for _, r := range reads {
		r = cutAdapter(r)
		strand := genome
		start := place(r.letters, strand)
		if start < 0 {
			strand = other
			start = place(r.letters, strand)
		}
		if start < 0 {
			continue
		}
		n := differ(r.letters, strand[start:start+len(r.letters)])
		if n > 15 {
			strange++
			continue
		}
		compared++
		letters += len(r.letters)
		seen += n
		promised += wrongLetters(r.scores)
	}
	fmt.Println(compared, "reads compared,", letters, "letters")
	fmt.Printf("wrong letters promised: %.0f\n", promised)
	fmt.Println("letters that differ:   ", seen)
	fmt.Println("reads set aside:       ", strange)
}
