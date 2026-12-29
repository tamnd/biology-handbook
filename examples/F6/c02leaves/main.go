package main

import "fmt"

// region program
func main() {
	sumMillimetres := 0.0
	sumMillimetres = sumMillimetres + 61
	sumMillimetres = sumMillimetres + 58
	sumMillimetres = sumMillimetres + 67
	sumMillimetres = sumMillimetres + 72
	sumMillimetres = sumMillimetres + 55
	sumMillimetres = sumMillimetres + 63
	sumMillimetres = sumMillimetres + 60
	sumMillimetres = sumMillimetres + 69
	sumMillimetres = sumMillimetres + 64
	sumMillimetres = sumMillimetres + 57
	meanMillimetres := sumMillimetres / 10
	fmt.Printf("mean of 10 leaves: %.1f mm\n", meanMillimetres)
}

// endregion
