// Not printed in the book: it checks what the text says in passing.
package main

import "fmt"

// region program
func main() {
	beakMillimetres := 39.9
	sprouted := 17
	first, second := 0.1, 0.4
	var spot byte = 250
	var empty byte
	fmt.Printf("%.0f %.0f\n", 39.5, 38.5)
	fmt.Println(int(beakMillimetres), sprouted/20.0)
	fmt.Println(first+second == 0.5)
	fmt.Println(spot+10, empty-1)
	fmt.Println(float64(270e6), 5/3, 20/5, 20%5)
}

// endregion
