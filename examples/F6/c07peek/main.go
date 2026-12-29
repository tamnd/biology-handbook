// Peek shows the first lines of a text file and counts them all.
package main

import (
	"bufio"
	"fmt"
	"log"
	"os"
)

// peek prints the start of the first lines of a file and gives
// back the number of all its lines.
// region peek
func peek(name string, show int) (int, error) {
	file, err := os.Open(name)
	if err != nil {
		return 0, err
	}
	defer file.Close() // happens when peek ends, in each case

	lines := 0
	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		lines++
		if lines <= show {
			fmt.Printf("%d: %.54s\n", lines, scanner.Text())
		}
	}
	return lines, scanner.Err()
}

// endregion

// region main
func main() {
	log.SetFlags(0) // messages without the time of day
	if len(os.Args) != 2 {
		log.Fatal("use: go run . FILE")
	}
	lines, err := peek(os.Args[1], 3)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(lines, "lines")
}

// endregion
