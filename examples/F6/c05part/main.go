// Sparrows counted on seven days, and a part of the row.
package main

import "fmt"

func main() {
	// region part
	week := []int{4, 7, 5, 9, 12, 0, 3}
	weekend := week[5:7]
	weekend[0] = 8
	fmt.Println(week, len(weekend))
	// endregion
}
