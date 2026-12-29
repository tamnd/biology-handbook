// Sol3 gives the mean body mass for each species and sex.
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
	"slices"
	"strconv"
	"strings"
)

func readAll(name string) ([][]string, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	defer file.Close()
	return csv.NewReader(file).ReadAll()
}

// region groups

// groupMeans gives the number of birds and the mean mass of each
// group. The name of a group is its species and its sex.
func groupMeans(rows [][]string) (
	n map[string]int, means map[string]float64,
) {
	n, means = map[string]int{}, map[string]float64{}
	for _, row := range rows[1:] {
		mass, err := strconv.ParseFloat(row[12], 64)
		if err != nil || row[13] == "NA" {
			continue
		}
		group := strings.Fields(row[2])[0] + " " + row[13]
		n[group]++
		means[group] += mass
	}
	for group := range means {
		means[group] /= float64(n[group])
	}
	return n, means
}

// endregion

func main() {
	log.SetFlags(0)
	rows, err := readAll(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	n, means := groupMeans(rows)
	var groups []string
	for group := range means {
		groups = append(groups, group)
	}
	slices.Sort(groups)
	for _, group := range groups {
		fmt.Printf("%-17s %3d %7.1f g\n", group, n[group], means[group])
	}
}
