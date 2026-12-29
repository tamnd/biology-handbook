package main

import (
	"fmt"
	"math"
)

// region program
func main() {
	areaSquareMillimetres := 12.6
	diameterMillimetres := math.Sqrt(4 * areaSquareMillimetres / math.Pi)
	fmt.Printf("%.1f mm\n", diameterMillimetres)
}

// endregion
