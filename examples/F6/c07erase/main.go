// Erase shows a program that empties the file it should read.
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
)

// region count

// countRows says how many rows a table has.
func countRows(name string) (int, error) {
	file, err := os.Create(name)
	if err != nil {
		return 0, err
	}
	defer file.Close()
	rows, err := csv.NewReader(file).ReadAll()
	return len(rows), err
}

// endregion

func main() {
	n, err := countRows("copy.csv")
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(n, "rows")
}
