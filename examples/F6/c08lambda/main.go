package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give the name of one FASTA file")
	}
	name, dna, err := readFasta(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(name)
	fmt.Println("letters:", len(dna))
	// region count
	others := len(dna)
	for _, letter := range []string{"A", "C", "G", "T"} {
		n := strings.Count(dna, letter)
		others -= n
		fmt.Printf("%s %6d\n", letter, n)
	}
	fmt.Println("other signs:", others)
	// endregion
}
