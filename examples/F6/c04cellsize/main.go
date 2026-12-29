package main

import (
	"fmt"
	"math"
)

// region program
// ballVolume gives the volume of a ball in µm³.
// widthMicro is the width of the ball in µm.
func ballVolume(widthMicro float64) float64 {
	return math.Pi / 6 * widthMicro * widthMicro * widthMicro
}

func main() {
	fmt.Printf("bacterium %.2f\n", ballVolume(1))
	fmt.Printf("yeast     %.2f\n", ballVolume(5))
	fmt.Printf("human egg %.2f\n", ballVolume(120))
}

// endregion
