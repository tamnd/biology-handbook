// Water for a row of pots, by the dryness of the soil.
package main

import "fmt"

func main() {
	// region loop
	for pot := range 5 {
		drySoilPercent := 20 * pot
		if drySoilPercent > 60 {
			fmt.Println("pot", pot, "gets much water")
		} else if drySoilPercent >= 40 {
			fmt.Println("pot", pot, "gets some water")
		} else {
			fmt.Println("pot", pot, "waits")
		}
	}
	// endregion
}
