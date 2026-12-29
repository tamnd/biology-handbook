// region program
package main

import "fmt"

func main() {
	massGrams := 3950
	bagGrams := 150
	flipperMillimetres := 186
	massGrams = massGrams - bagGrams
	fmt.Println(massGrams, "g")
}

// endregion
