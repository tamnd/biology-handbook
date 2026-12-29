// The same bean, with a loop that waits for something that never comes.
package main

import "fmt"

func main() {
	massMilligrams, fullMilligrams := 200.0, 400.0
	hours := 0
	// region loop
	for massMilligrams < fullMilligrams {
		gap := fullMilligrams - massMilligrams
		massMilligrams += 0.1 * gap
		hours++
		if hours%100 == 0 {
			fmt.Printf("hour %d: %.1f mg\n", hours, massMilligrams)
		}
	}
	// endregion
}
