package main

import (
	"encoding/csv"
	"errors"
	"fmt"
	"os"
	"strconv"
)

type penguin struct {
	species string  // "Adelie", "Chinstrap" or "Gentoo"
	flipper float64 // flipper length in mm
	mass    float64 // body mass in g
}

const (
	speciesColumn = "Species"
	flipperColumn = "Flipper Length (mm)"
	massColumn    = "Body Mass (g)"
)

// shortName holds each spelling that the table may use.
var shortName = map[string]string{
	"Adelie Penguin (Pygoscelis adeliae)":       "Adelie",
	"Chinstrap penguin (Pygoscelis antarctica)": "Chinstrap",
	"Gentoo penguin (Pygoscelis papua)":         "Gentoo",
}

// columns gives the place of each column name in the header. A
// table without one of the three columns gives an error.
func columns(header []string) (map[string]int, error) {
	at := map[string]int{}
	for i, name := range header {
		at[name] = i
	}
	needed := []string{speciesColumn, flipperColumn, massColumn}
	for _, name := range needed {
		if _, ok := at[name]; !ok {
			return nil, fmt.Errorf("no column with the name %q", name)
		}
	}
	return at, nil
}

// toPenguin turns one row of the table into a penguin. The error
// says why a row cannot be used.
func toPenguin(row []string, at map[string]int) (penguin, error) {
	var bird penguin
	var err error
	cell := row[at[speciesColumn]]
	bird.species = shortName[cell]
	if bird.species == "" {
		return bird, fmt.Errorf("species is %q", cell)
	}
	cell = row[at[flipperColumn]]
	bird.flipper, err = strconv.ParseFloat(cell, 64)
	if err != nil {
		return bird, fmt.Errorf("flipper length is %q", cell)
	}
	cell = row[at[massColumn]]
	bird.mass, err = strconv.ParseFloat(cell, 64)
	if err != nil {
		return bird, fmt.Errorf("body mass is %q", cell)
	}
	// region check
	if !(bird.flipper >= 100 && bird.flipper <= 300) {
		return bird, fmt.Errorf("flipper of %v mm", bird.flipper)
	}
	if !(bird.mass >= 1000 && bird.mass <= 10000) {
		return bird, fmt.Errorf("mass of %v g", bird.mass)
	}
	// endregion
	return bird, nil
}

// readPenguins reads the table. It keeps the birds that it can
// use, and gives one line of text for each row that it left out.
func readPenguins(name string) (
	birds []penguin, skipped []string, err error,
) {
	file, err := os.Open(name)
	if err != nil {
		return nil, nil, err
	}
	defer file.Close()
	rows, err := csv.NewReader(file).ReadAll()
	if err != nil {
		return nil, nil, err
	}
	if len(rows) == 0 {
		return nil, nil, errors.New("the file is empty")
	}
	at, err := columns(rows[0])
	if err != nil {
		return nil, nil, err
	}
	for i, row := range rows[1:] {
		bird, err := toPenguin(row, at)
		if err != nil {
			note := fmt.Sprintf("line %d: left out, %v", i+2, err)
			skipped = append(skipped, note)
			continue
		}
		birds = append(birds, bird)
	}
	return birds, skipped, nil
}
