package main

import "fmt"

// region program
// divide lets each cell in the dish divide once.
func divide(cells int) {
	cells = cells * 2
	fmt.Println("in the function:", cells)
}

func main() {
	cells := 100
	divide(cells)
	fmt.Println("in main:        ", cells)
}

// endregion
