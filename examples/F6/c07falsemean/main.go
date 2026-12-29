// Falsemean cuts each line at every comma. It runs, and its
// answer is wrong: it shows why a table needs a CSV reader.
package main

import (
	"bufio"
	"errors"
	"fmt"
	"log"
	"os"
	"strconv"
	"strings"
)

func readMasses(name string) ([]float64, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	defer file.Close()

	var masses []float64
	scanner := bufio.NewScanner(file)
	// region loop
	for scanner.Scan() {
		pieces := strings.Split(scanner.Text(), ",")
		mass, err := strconv.ParseFloat(pieces[12], 64)
		if err != nil {
			continue // the header, or a cell without a number
		}
		masses = append(masses, mass)
	}
	// endregion
	return masses, scanner.Err()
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
