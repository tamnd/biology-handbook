package main

import "fmt"

// region program
func main() {
	seedlings := 17
	fullPots := seedlings / 5
	leftOver := seedlings % 5
	fmt.Println(fullPots, "full pots and", leftOver, "left over")
}

// endregion
