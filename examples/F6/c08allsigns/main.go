package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

// region main
func main() {
	data, err := os.ReadFile("lambda.fasta")
	if err != nil {
		log.Fatal(err)
	}
	dna := string(data)
	fmt.Println("letters:", len(dna))
	fmt.Println("A:", strings.Count(dna, "A"))
}

// endregion
