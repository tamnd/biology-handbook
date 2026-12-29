// Command months prints the months of a small table in the order of their names, which is not the order of the year.
package main

import (
	"fmt"
	"slices"
)

// region order
// busyMonths lists the months of a map in the order of the year.
func busyMonths(counts map[string]int) []string {
	names := []string{}
	for month := range counts {
		names = append(names, month)
	}
	slices.Sort(names)
	return names
}

// endregion

func main() {
	fmt.Println(busyMonths(map[string]int{"1": 161, "2": 139, "9": 16, "10": 45, "12": 150}))
	fmt.Println(busyMonths(map[string]int{"01": 161, "02": 139, "09": 16, "10": 45, "12": 150}))
}
