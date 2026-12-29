package main

import "fmt"

// region program
func main() {
	whaleGrams := 270e6
	bacteriumGrams := 1e-12
	togetherGrams := whaleGrams + bacteriumGrams
	fmt.Println(togetherGrams == whaleGrams)
	fmt.Println(togetherGrams - whaleGrams)
}

// endregion
