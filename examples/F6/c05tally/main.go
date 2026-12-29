// A tally of the birds of one morning.
package main

import (
	"fmt"
	"slices"
)

func main() {
	birds := []string{"tree sparrow", "spotted dove", "tree sparrow",
		"great egret", "tree sparrow", "red-whiskered bulbul",
		"spotted dove", "tree sparrow"}

	// region tally
	counts := map[string]int{}
	for _, name := range birds {
		counts[name]++
	}
	names := []string{}
	for name := range counts {
		names = append(names, name)
	}
	slices.Sort(names)
	for _, name := range names {
		fmt.Println(counts[name], name)
	}
	// endregion
}
