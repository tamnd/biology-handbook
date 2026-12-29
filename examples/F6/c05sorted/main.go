// Five birds, the lightest first.
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type penguin struct {
	species string  // "Adelie", "Chinstrap" or "Gentoo"
	flipper float64 // flipper length in mm
	mass    float64 // body mass in g
}

// region by-mass
func byMass(a, b penguin) int {
	return cmp.Compare(a.mass, b.mass)
}

// endregion

func main() {
	birds := []penguin{
		{"Adelie", 181, 3750},
		{"Chinstrap", 192, 3500},
		{"Gentoo", 211, 4500},
		{"Adelie", 186, 3800},
		{"Gentoo", 230, 5700},
	}
	// region sort
	slices.SortFunc(birds, byMass)
	for _, b := range birds {
		fmt.Println(b.mass, "g", b.species)
	}
	// endregion
}
