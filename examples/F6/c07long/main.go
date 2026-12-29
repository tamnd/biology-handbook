// Long turns a table with one column for each day into a table
// with one row for each measurement.
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
	"strings"
)

// region long

// long gives one row for each plant and each day.
func long(rows [][]string) [][]string {
	days := rows[0][1:] // the header holds data: the days
	result := [][]string{{"plant", "day", "height_mm"}}
	for _, row := range rows[1:] {
		for i, height := range row[1:] {
			one := []string{row[0], days[i], height}
			result = append(result, one)
		}
	}
	return result
}

// endregion

func main() {
	log.SetFlags(0)
	file, err := os.Open("wide.csv")
	if err != nil {
		log.Fatal(err)
	}
	defer file.Close()
	rows, err := csv.NewReader(file).ReadAll()
	if err != nil {
		log.Fatal(err)
	}
	for _, row := range long(rows) {
		fmt.Println(strings.Join(row, ","))
	}
}
