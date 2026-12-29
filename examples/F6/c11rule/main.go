// Numbers that look mixed, made by a rule that a pencil can follow.
package main

import "fmt"

// region next

// next gives the number that follows. The result is always one of
// the 16 numbers from 0 to 15.
func next(number int) int {
	return (5*number + 3) % 16
}

// endregion

func main() {
	// region loop
	number := 7
	for range 18 {
		number = next(number)
		fmt.Print(number, " ")
	}
	fmt.Println()
	// endregion
}
