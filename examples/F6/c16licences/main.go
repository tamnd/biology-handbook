// Command licences counts the records of a table of data sets by licence.
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
	"strconv"
)

// A source is one data set under one licence.
type source struct {
	doi, licence string
	records      int
}

// tally adds up the records of each licence.
func tally(sources []source) map[string]int {
	records := map[string]int{}
	for _, s := range sources {
		records[s.licence] += s.records
	}
	return records
}

// region credit
// credit writes the line that CC BY asks for.
func credit(s source) string {
	return fmt.Sprintf("https://doi.org/%s, %s, %d records",
		s.doi, s.licence, s.records)
}

// endregion

func readSources(name string) ([]source, error) {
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
	var sources []source
	for _, row := range rows[1:] {
		n, err := strconv.Atoi(row[at["records"]])
		if err != nil {
			return nil, err
		}
		sources = append(sources, source{row[at["doi"]], row[at["licence"]], n})
	}
	return sources, nil
}

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give the name of the table, such as datasets.csv")
	}
	sources, err := readSources(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	records := tally(sources)
	for _, licence := range []string{"CC BY 4.0", "CC BY-NC 4.0"} {
		fmt.Printf("%-13s %5d\n", licence, records[licence])
	}
	for _, s := range sources {
		if s.licence == "CC BY 4.0" {
			fmt.Println(credit(s))
		}
	}
}
