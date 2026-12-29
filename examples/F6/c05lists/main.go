// Two lists that belong together, with a wrong result.
package main

import (
	"fmt"
	"slices"
)

func main() {
	// region lists
	species := []string{"Gentoo", "Adelie", "Chinstrap"}
	masses := []float64{4500, 3750, 3500}
	slices.Sort(species)
	for i, name := range species {
		fmt.Println(name, masses[i], "g")
	}
	// endregion
}
