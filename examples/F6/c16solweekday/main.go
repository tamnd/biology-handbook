// Command weekday counts the records of tree sparrows by the day of the week.
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
	"time"
)

// region weekday
// weekday gives the day of the week of a date such as 2023-03-17.
func weekday(date string) (time.Weekday, error) {
	day, err := time.Parse("2006-01-02", date)
	return day.Weekday(), err
}

// endregion

func main() {
	if len(os.Args) != 2 {
		log.Fatal("give the name of the table, such as records.csv")
	}
	file, err := os.Open(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	defer file.Close()
	rows, err := csv.NewReader(file).ReadAll()
	if err != nil {
		log.Fatal(err)
	}
	var counts [7]int
	for _, row := range rows[1:] {
		day, err := weekday(row[1])
		if err != nil {
			log.Fatal(err)
		}
		counts[day]++
	}
	for day, n := range counts {
		fmt.Printf("%-9s %4d\n", time.Weekday(day), n)
	}
}
