package main

import (
	"fmt"
	"math"
)

// region program
// ballSizes gives the surface (µm²) and the volume (µm³)
// of a ball. widthMicro is its width in µm.
func ballSizes(widthMicro float64) (float64, float64) {
	surface := math.Pi * widthMicro * widthMicro
	volume := surface * widthMicro / 6
	return surface, volume
}

func main() {
	surface, volume := ballSizes(5)
	fmt.Printf("surface %.1f\n", surface)
	fmt.Printf("volume  %.1f\n", volume)
	fmt.Printf("surface for each µm³ %.2f\n", surface/volume)
}

// endregion
