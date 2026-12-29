package main

import "fmt"

// region program
func main() {
	code := "N1A2"
	flipperMillimetres := 186
	beakMillimetres := 39.5
	clutchComplete := true
	fmt.Printf("%T %T\n", code, flipperMillimetres)
	fmt.Printf("%T %T\n", beakMillimetres, clutchComplete)
	fmt.Printf("%s: flipper %d mm, beak %.1f mm\n",
		code, flipperMillimetres, beakMillimetres)
	fmt.Printf("clutch complete: %v\n", clutchComplete)
}

// endregion
