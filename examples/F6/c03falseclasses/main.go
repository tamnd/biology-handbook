// One bean goes into one of three boxes, by its mass.
package main

import "fmt"

func main() {
	massMilligrams := 480

	switch {
	// region cases
	case massMilligrams > 300:
		fmt.Println("middle")
	case massMilligrams > 400:
		fmt.Println("large")
	// endregion
	default:
		fmt.Println("small")
	}
}
