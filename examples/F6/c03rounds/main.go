// Four loops: how many rounds does each one make?
package main

import "fmt"

func main() {
	rounds := 0
	// region loops
	for i := 0; i < 6; i++ { // loop A
		rounds++
	}
	for i := 1; i <= 6; i++ { // loop B
		rounds++
	}
	for i := 6; i < 6; i++ { // loop C
		rounds++
	}
	for i := 0; i < 6; i += 2 { // loop D
		rounds++
	}
	// endregion
	fmt.Println(rounds, "rounds in all")
}
