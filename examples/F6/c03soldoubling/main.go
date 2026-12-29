// One cell divides, and all its offspring divide, until a billion.
package main

import "fmt"

func main() {
	// region loop
	cells, doublings := 1, 0
	for cells < 1000000000 {
		cells += cells
		doublings++
	}
	// endregion
	fmt.Println(doublings, "doublings give", cells, "cells")
	fmt.Println("that takes", doublings*20/60, "hours at 20 minutes each")
}
