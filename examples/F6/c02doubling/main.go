package main

import "fmt"

// region program
func main() {
	cells := 4611686018427387904 // 1 cell, doubled 62 times
	fmt.Println(cells)
	cells = cells * 2
	fmt.Println(cells)
	cells = cells * 2
	fmt.Println(cells)
}

// endregion
