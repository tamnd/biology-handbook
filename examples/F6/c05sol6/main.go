// A tally with the commonest bird first.
package main

import (
	"cmp"
	"fmt"
	"slices"
)

// region line
type line struct {
	name  string
	count int
}

func mostFirst(a, b line) int {
	return cmp.Compare(b.count, a.count)
}

// endregion

func main() {
	counts := map[string]int{"great egret": 1, "spotted dove": 2,
		"tree sparrow": 4}
	// region sort
	lines := []line{}
	for name, count := range counts {
		lines = append(lines, line{name, count})
	}
	slices.SortFunc(lines, mostFirst)
	fmt.Println(lines)
	// endregion
}
