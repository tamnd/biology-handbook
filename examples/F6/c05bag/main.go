// A penguin that was weighed in a bag.
package main

import "fmt"

// region penguin
type penguin struct {
	species string  // "Adelie", "Chinstrap" or "Gentoo"
	flipper float64 // flipper length in mm
	mass    float64 // body mass in g
}

// endregion

// region take-off
func takeOffCopy(bird penguin, bag float64) {
	bird.mass -= bag
}

func takeOff(bird *penguin, bag float64) {
	bird.mass -= bag
}

// endregion

func main() {
	// region use
	bird := penguin{species: "Gentoo", flipper: 211, mass: 4750}
	takeOffCopy(bird, 250)
	fmt.Println(bird.species, bird.mass, "g")
	takeOff(&bird, 250)
	fmt.Println(bird.species, bird.mass, "g")
	// endregion
}
