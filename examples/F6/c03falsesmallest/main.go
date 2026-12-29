// The lightest of the made-up beans, with a wrong answer.
package main

import "fmt"

func main() {
	// region loop
	smallestMilligrams := 0
	for seed := range 10000 {
		massMilligrams := 200 + seed*93%301
		if massMilligrams < smallestMilligrams {
			smallestMilligrams = massMilligrams
		}
	}
	// endregion
	fmt.Println("the lightest bean has", smallestMilligrams, "mg")
}
