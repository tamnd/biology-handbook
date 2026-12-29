// WRONG: this program counts the lines that begin with @.
package main

import (
	"bufio"
	"fmt"
	"log"
	"os"
	"strings"
)

// countReads counts the lines that begin with the sign @.
func countReads(fileName string) (int, error) {
	file, err := os.Open(fileName)
	if err != nil {
		return 0, err
	}
	defer file.Close()
	count := 0
	// region count
	lines := bufio.NewScanner(file)
	for lines.Scan() {
		if strings.HasPrefix(lines.Text(), "@") {
			count++
		}
	}
	// endregion
	return count, lines.Err()
}

func main() {
	log.SetFlags(0)
	count, err := countReads(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(count, "reads")
}
