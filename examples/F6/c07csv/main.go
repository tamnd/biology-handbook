// Csv reads a table with the CSV reader of the standard library
// and finds a column by its name.
package main

import (
	"encoding/csv"
	"errors"
	"fmt"
	"log"
	"os"
	"strconv"
)

// region columns

// columns gives the place of each column name in the header.
func columns(header []string) map[string]int {
	at := map[string]int{}
	for i, name := range header {
		at[name] = i
	}
	return at
}

// endregion

func readMasses(name string) ([]float64, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	defer file.Close()

	var masses []float64
	// region rows
	rows, err := csv.NewReader(file).ReadAll()
	if err != nil {
		return nil, err
	}
	at := columns(rows[0])
	for _, row := range rows[1:] {
		cell := row[at["Body Mass (g)"]]
		mass, err := strconv.ParseFloat(cell, 64)
		if err != nil {
			continue // a cell without a number
		}
		masses = append(masses, mass)
	}
	// endregion
	return masses, nil
}

// mean is the function of Chapter 5.
func mean(xs []float64) (float64, error) {
	if len(xs) == 0 {
		return 0, errors.New("mean of no values")
	}
	sum := 0.0
	for _, x := range xs {
		sum += x
	}
	return sum / float64(len(xs)), nil
}

func main() {
	log.SetFlags(0)
	if len(os.Args) != 2 {
		log.Fatal("use: go run . FILE")
	}
	masses, err := readMasses(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	m, err := mean(masses)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("%d birds, mean body mass %.1f g\n", len(masses), m)
}
