// Heavy prints a small picture made of letters.
package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

func main() {
	log.SetFlags(0)
	if len(os.Args) != 2 {
		log.Fatal("use: go run . FILE.csv")
	}
	birds, _, err := readPenguins(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region picture
	count := map[int]int{}
	for _, b := range birds {
		if b.species == "Gentoo" {
			count[int(b.mass)/500]++
		}
	}
	for k := 7; k <= 12; k++ {
		fmt.Printf("%4d %s\n", k*500, strings.Repeat("*", count[k]))
	}
	// endregion
}
