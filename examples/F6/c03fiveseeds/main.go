// Five beans from a drawer with made-up masses.
package main

import "fmt"

func main() {
	// region loop
	for seed := range 5 {
		massMilligrams := 200 + seed*93%301
		fmt.Println("bean", seed, "has", massMilligrams, "mg")
	}
	// endregion
}
