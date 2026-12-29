package main

import "fmt"

// region program
func main() {
	whaleGrams := 270e6
	bacteriumGrams := 1e-12
	fmt.Println(whaleGrams + bacteriumGrams - whaleGrams)
	fmt.Println(whaleGrams - whaleGrams + bacteriumGrams)
}

// endregion
