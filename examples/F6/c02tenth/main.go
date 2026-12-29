package main

import "fmt"

// region program
func main() {
	fmt.Println(0.1 + 0.2)

	firstMillilitres := 0.1
	secondMillilitres := 0.2
	totalMillilitres := firstMillilitres + secondMillilitres
	fmt.Println(totalMillilitres)
	fmt.Println(totalMillilitres == 0.3)
	fmt.Printf("%.2f mL\n", totalMillilitres)
	fmt.Printf("%.20f\n", firstMillilitres)
}

// endregion
