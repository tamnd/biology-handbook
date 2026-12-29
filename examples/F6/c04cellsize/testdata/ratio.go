package main

import (
	"fmt"
	"math"
)

func ballVolume(widthMicro float64) float64 {
	return math.Pi / 6 * widthMicro * widthMicro * widthMicro
}

func main() {
	// region ratio
	fmt.Printf("%.0f\n", ballVolume(120)/ballVolume(5))
	// endregion
}
