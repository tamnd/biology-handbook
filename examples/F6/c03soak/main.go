// A bean takes up water, by a made-up rule, until it is nearly full.
package main

import "fmt"

func main() {
	// region loop
	massMilligrams, fullMilligrams := 200.0, 400.0
	hours := 0
	for massMilligrams < 390 {
		gap := fullMilligrams - massMilligrams
		massMilligrams += 0.1 * gap
		hours++
		if hours <= 3 {
			fmt.Printf("hour %d: %.1f mg\n", hours, massMilligrams)
		}
	}
	fmt.Printf("%d hours, %.1f mg, stop\n", hours, massMilligrams)
	// endregion
}
