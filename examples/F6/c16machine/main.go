// Command machine holds a function in the manner of a machine that writes code, with a fault, and its repair.
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
	"strconv"
)

// region faulty
// meanBirds returns the average number of birds per record.
func meanBirds(cells []string) float64 {
	total := 0
	for _, cell := range cells {
		birds, _ := strconv.Atoi(cell)
		total += birds
	}
	return float64(total) / float64(len(cells))
}

// endregion

// region repaired
// meanCounted leaves out the records without a number of birds.
func meanCounted(cells []string) (mean float64, counted int) {
	total := 0
	for _, cell := range cells {
		birds, err := strconv.Atoi(cell)
		if err != nil {
			continue
		}
		total += birds
		counted++
	}
	return float64(total) / float64(counted), counted
}

// endregion

func readCounts(name string) ([]string, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	defer file.Close()
	rows, err := csv.NewReader(file).ReadAll()
	if err != nil {
		return nil, err
	}
	at := map[string]int{}
	for i, column := range rows[0] {
		at[column] = i
	}
	var cells []string
	for _, row := range rows[1:] {
		cells = append(cells, row[at["count"]])
	}
	return cells, nil
}

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give the name of the table, such as records.csv")
	}
	cells, err := readCounts(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("first version: %.2f birds per record\n", meanBirds(cells))
	mean, counted := meanCounted(cells)
	fmt.Printf("repaired:      %.2f birds in %d records\n", mean, counted)
}
