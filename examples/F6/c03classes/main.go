// One bean goes into one of three boxes, by its mass.
package main

import "fmt"

func main() {
	massMilligrams := 480

	// region switch
	switch {
	case massMilligrams > 400:
		fmt.Println("large")
	case massMilligrams > 300:
		fmt.Println("middle")
	default:
		fmt.Println("small")
	}
	// endregion
}
