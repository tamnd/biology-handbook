// The mean of made-up bean masses, with a wrong answer.
package main

import "fmt"

func main() {
	const seeds = 10000
	sum := 0
	// region loop
	for seed := range seeds {
		sum = 0
		massMilligrams := 200 + seed*93%301
		sum += massMilligrams
	}
	// endregion
	mean := float64(sum) / seeds
	fmt.Println("sum: ", sum, "mg")
	fmt.Printf("mean: %.2f mg\n", mean)
}
