// A map of a tray of 8 rows and 12 columns: # is a heavy bean.
package main

import "fmt"

func main() {
	// region loop
	heavy := 0
	for row := range 8 {
		for column := range 12 {
			seed := 12*row + column
			if 200+seed*93%301 > 350 {
				fmt.Printf("#")
				heavy++
			} else {
				fmt.Printf(".")
			}
		}
		fmt.Println()
	}
	fmt.Println(heavy, "heavy beans in the tray")
	// endregion
}
