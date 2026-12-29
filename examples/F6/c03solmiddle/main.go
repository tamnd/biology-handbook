// Beans of a middle size, for a fair test of two soils.
package main

import "fmt"

func main() {
	middle := 0
	for seed := range 10000 {
		massMilligrams := 200 + seed*93%301
		// region question
		if massMilligrams >= 300 && massMilligrams <= 400 {
			middle++
		}
		// endregion
	}
	fmt.Println(middle, "beans of 10000 are of middle size")
}
