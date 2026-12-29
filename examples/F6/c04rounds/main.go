package main

import "fmt"

// region program
// divide gives the number of cells after one round of division.
func divide(cells int) int {
	return cells * 2
}

// endregion

func main() {
	// region loop
	cells := 100
	for round := range 3 {
		cells = divide(cells)
		fmt.Println("round", round+1, "cells", cells)
	}
	// endregion
}
