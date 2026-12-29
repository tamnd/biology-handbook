package main

import (
	"fmt"
	"math"
)

// region program
func main() {
	firstMillilitres := 0.1
	secondMillilitres := 0.2
	totalMillilitres := firstMillilitres + secondMillilitres
	gapMillilitres := math.Abs(totalMillilitres - 0.3)
	toleranceMillilitres := 0.001 // the pipette is no better
	fmt.Println(gapMillilitres)
	fmt.Println(gapMillilitres < toleranceMillilitres)
}

// endregion
