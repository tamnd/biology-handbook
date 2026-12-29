// region whole
package main

import "fmt"

// lives gives the state of one square in the next step.
func lives(alive bool, neighbours int) bool {
	if alive {
		return neighbours == 2 || neighbours == 3
	}
	return neighbours == 3
}

func main() {
	fmt.Println("neighbours  alive now  empty now")
	for n := range 9 {
		fmt.Printf("%10d  %9v", n, lives(true, n))
		fmt.Printf("  %9v\n", lives(false, n))
	}
}

// endregion
