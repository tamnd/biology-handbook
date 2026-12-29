// Five birds of the penguin table, and the gentoos among them.
package main

import "fmt"

type penguin struct {
	species string  // "Adelie", "Chinstrap" or "Gentoo"
	flipper float64 // flipper length in mm
	mass    float64 // body mass in g
}

func main() {
	// region table
	birds := []penguin{
		{"Adelie", 181, 3750},
		{"Chinstrap", 192, 3500},
		{"Gentoo", 211, 4500},
		{"Adelie", 186, 3800},
		{"Gentoo", 230, 5700},
	}
	gentoos := []penguin{}
	for _, b := range birds {
		if b.species == "Gentoo" {
			gentoos = append(gentoos, b)
		}
	}
	fmt.Println(gentoos)
	// endregion
}
