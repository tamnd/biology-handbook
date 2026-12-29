package main

import "fmt"

// region program
func main() {
	sumMillimetres := 181 + 186 + 195
	fmt.Println(sumMillimetres / 3)
	fmt.Printf("%.2f mm\n", float64(sumMillimetres)/3)
}

// endregion
