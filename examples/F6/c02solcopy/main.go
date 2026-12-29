package main

import "fmt"

// region program
func main() {
	eggs := 5
	chicks := eggs
	eggs = 3
	fmt.Println(eggs, chicks)
}

// endregion
