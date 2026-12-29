// Command sparrows counts the records of tree sparrows by month.
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
)

var months = []string{"Jan", "Feb", "Mar", "Apr", "May", "Jun",
	"Jul", "Aug", "Sep", "Oct", "Nov", "Dec"}

// region record
// A record says that somebody saw tree sparrows on a day.
type record struct {
	date  string // year, month, day: 2023-03-17
	count string // number of birds, or an empty text
}

// endregion

// region count
// countByMonth counts the records of each month, "01" to "12".
func countByMonth(records []record) map[string]int {
	counts := map[string]int{}
	for _, r := range records {
		counts[r.date[5:7]]++
	}
	return counts
}

// endregion

// readRecords reads the table and finds its columns by name.
func readRecords(name string) ([]record, error) {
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
	var records []record
	for _, row := range rows[1:] {
		records = append(records, record{row[at["date"]], row[at["count"]]})
	}
	return records, nil
}

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give the name of the table, such as records.csv")
	}
	records, err := readRecords(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	counts := countByMonth(records)
	total := 0
	for i, month := range months {
		n := counts[fmt.Sprintf("%02d", i+1)]
		fmt.Printf("%s %3d  ", month, n)
		total += n
		if i%6 == 5 {
			fmt.Println()
		}
	}
	fmt.Println(total, "records")
	if err := drawMonths("months.svg", counts); err != nil {
		log.Fatal(err)
	}
	if err := writeTrail("run.txt", os.Args[1]); err != nil {
		log.Fatal(err)
	}
}
