// Sol4 counts the cells with NA in each column.
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
)

func readAll(name string) ([][]string, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	defer file.Close()
	return csv.NewReader(file).ReadAll()
}

// region count

// countMissing gives the number of NA cells of each column.
func countMissing(rows [][]string) []int {
	missing := make([]int, len(rows[0]))
	for _, row := range rows[1:] {
		for i, cell := range row {
			if cell == "NA" || cell == "" {
				missing[i]++
			}
		}
	}
	return missing
}

// endregion

func main() {
	log.SetFlags(0)
	rows, err := readAll(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	for i, n := range countMissing(rows) {
		if n > 0 {
			fmt.Printf("%3d %s\n", n, rows[0][i])
		}
	}
}
