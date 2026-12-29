package main

import (
	"fmt"
	"math"
)

func main() {
	// region copies
	bacterium := 1.0 // width in µm
	yeast := 5.0
	egg := 120.0
	fmt.Println(math.Pi / 6 * bacterium * bacterium * bacterium)
	fmt.Println(math.Pi / 6 * yeast * yeast * bacterium)
	fmt.Println(math.Pi / 6 * egg * egg * egg)
	// endregion
}
