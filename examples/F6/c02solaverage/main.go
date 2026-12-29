package main

import "fmt"

// region program
func main() {
	var first byte = 200
	var second byte = 100
	fmt.Println((first + second) / 2)
	fmt.Println((int(first) + int(second)) / 2)
	fmt.Println(first/2 + second/2)
}

// endregion
