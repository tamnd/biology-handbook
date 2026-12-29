// Twins among the reads: sort, then look at neighbours.
package main

import (
	"fmt"
	"log"
	"os"
	"slices"
)

// region twins
// countExtra tells how many reads repeat a read before them.
func countExtra(reads []string) int {
	order := make([]string, len(reads))
	copy(order, reads) // the caller keeps the old order
	slices.Sort(order)
	extra := 0
	for i := 1; i < len(order); i++ {
		if order[i] == order[i-1] {
			extra++
		}
	}
	return extra
}

// endregion

func main() {
	log.SetFlags(0) // messages without the time of day
	reads, err := readReads(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(countExtra(reads), "reads repeat a read before them")
}
