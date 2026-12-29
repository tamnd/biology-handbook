package main

import "fmt"

// nextWeek gives the leaves of a pond of duckweed a week later.
func nextWeek(leaves int) int {
	return leaves * 3
}

func main() {
	// region loop
	leaves := 20
	for range 4 {
		nextWeek(leaves)
	}
	fmt.Println("after 4 weeks:", leaves)
	// endregion
}
