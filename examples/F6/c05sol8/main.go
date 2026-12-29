// A function that gives the right middle value and spoils the record.
package main

import (
	"fmt"
	"slices"
)

// region middle
func middle(xs []int) int {
	slices.Sort(xs)
	return xs[len(xs)/2]
}

// endregion

// region repaired
func middleOfCopy(xs []int) int {
	sorted := make([]int, len(xs))
	copy(sorted, xs)
	slices.Sort(sorted)
	return sorted[len(sorted)/2]
}

// endregion

func main() {
	// region use
	week := []int{4, 7, 5, 9, 12, 0, 3}
	fmt.Println(middle(week), "sparrows, first day", week[0])
	// endregion
	week = []int{4, 7, 5, 9, 12, 0, 3}
	fmt.Println(middleOfCopy(week), "sparrows, first day", week[0])
}
