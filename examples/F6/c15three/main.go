// Three does in Go what slope.py and slope.R do: it reads the
// penguin table, leaves out the holes and fits one line.
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
	"slices"
	"strconv"
)

// region read

// readBirds gives the flipper lengths in mm and the body masses
// in g of all birds that have both.
func readBirds(name string) (flipper, mass []float64, err error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, nil, err
	}
	defer file.Close()
	raw, err := csv.NewReader(file).ReadAll()
	if err != nil {
		return nil, nil, err
	}
	if len(raw) == 0 {
		return nil, nil, fmt.Errorf("%s has no rows", name)
	}
	f := slices.Index(raw[0], "Flipper Length (mm)")
	m := slices.Index(raw[0], "Body Mass (g)")
	if f < 0 || m < 0 {
		return nil, nil, fmt.Errorf("%s: a column is missing", name)
	}
	for _, row := range raw[1:] {
		if row[f] == "NA" || row[m] == "NA" {
			continue
		}
		mm, errF := strconv.ParseFloat(row[f], 64)
		g, errM := strconv.ParseFloat(row[m], 64)
		if errF != nil || errM != nil {
			return nil, nil, fmt.Errorf("bad cell in %v", row)
		}
		flipper = append(flipper, mm)
		mass = append(mass, g)
	}
	return flipper, mass, nil
}

// endregion

// fitLine gives the line of least squares through some points.
func fitLine(xs, ys []float64) (slope, start float64, err error) {
	if len(xs) == 0 || len(xs) != len(ys) {
		return 0, 0, fmt.Errorf("%d xs and %d ys", len(xs), len(ys))
	}
	mx, my := 0.0, 0.0
	for i := range xs {
		mx += xs[i] / float64(len(xs))
		my += ys[i] / float64(len(ys))
	}
	top, bottom := 0.0, 0.0
	for i := range xs {
		dx := xs[i] - mx
		top += dx * (ys[i] - my)
		bottom += dx * dx
	}
	if bottom == 0 {
		return 0, 0, fmt.Errorf("all xs are equal, so no line")
	}
	slope = top / bottom
	return slope, my - slope*mx, nil
}

func main() {
	log.SetFlags(0)
	if len(os.Args) != 2 {
		log.Fatal("use: go run . FILE.csv")
	}
	// region main
	flipper, mass, err := readBirds(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	slope, _, err := fitLine(flipper, mass)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("%d birds, %.2f g for 1 mm\n", len(mass), slope)
	// endregion
}
