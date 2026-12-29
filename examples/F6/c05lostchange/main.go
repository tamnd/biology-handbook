// A correction that is lost, and the correction that stays.
package main

import "fmt"

type penguin struct {
	species string  // "Adelie", "Chinstrap" or "Gentoo"
	flipper float64 // flipper length in mm
	mass    float64 // body mass in g
}

func main() {
	birds := []penguin{
		{"Adelie", 181, 3750},
		{"Chinstrap", 192, 3500},
		{"Gentoo", 211, 4500},
		{"Adelie", 186, 3800},
		{"Gentoo", 230, 5700},
	}
	// region lost
	for _, b := range birds {
		b.mass -= 25
	}
	fmt.Println("first loop: ", birds[0].mass, "g")
	for i := range birds {
		birds[i].mass -= 25
	}
	fmt.Println("second loop:", birds[0].mass, "g")
	// endregion
}
