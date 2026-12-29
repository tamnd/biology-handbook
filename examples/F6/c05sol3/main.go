// An append to a part of a row, with a surprise.
package main

import "fmt"

func main() {
	// region part
	week := []int{4, 7, 5, 9}
	firstDays := week[:2]
	firstDays = append(firstDays, 100)
	fmt.Println(week)
	// endregion
	week = []int{4, 7, 5, 9}
	// region repair
	firstDays = make([]int, 2)
	copy(firstDays, week)
	firstDays = append(firstDays, 100)
	fmt.Println(week)
	// endregion
}
