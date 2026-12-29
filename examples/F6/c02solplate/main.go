package main

import "fmt"

// region program
func main() {
	const columns = 12
	sample := 50
	row := (sample-1)/columns + 1
	column := (sample-1)%columns + 1
	fmt.Println("row", row, "column", column)
}

// endregion
