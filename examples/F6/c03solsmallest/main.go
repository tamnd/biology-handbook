// The lightest of the made-up beans.
package main

import "fmt"

func main() {
	// region loop
	smallestMilligrams := 501 // more than any bean here
	for seed := range 10000 {
		massMilligrams := 200 + seed*93%301
		if massMilligrams < smallestMilligrams {
			smallestMilligrams = massMilligrams
		}
	}
	fmt.Println("the lightest bean has", smallestMilligrams, "mg")
	// endregion
}
