// The mean of ten thousand made-up bean masses.
package main

import "fmt"

func main() {
	// region loop
	const seeds = 10000
	sum := 0
	for seed := range seeds {
		massMilligrams := 200 + seed*93%301
		sum += massMilligrams
	}
	mean := float64(sum) / seeds
	fmt.Println("sum: ", sum, "mg")
	fmt.Printf("mean: %.2f mg\n", mean)
	// endregion
}
