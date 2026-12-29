package main

import (
	"fmt"
	"math"
)

// region program
// rodVolume gives the volume (µm³) of a rod with round ends:
// a cylinder, and two half balls that make one ball.
// long is the whole length and wide the width, both in µm.
func rodVolume(long, wide float64) float64 {
	cylinder := math.Pi / 4 * wide * wide * (long - wide)
	ball := math.Pi / 6 * wide * wide * wide
	return cylinder + ball
}

// endregion

func main() {
	fmt.Printf("%.2f\n", rodVolume(1, 1))
	fmt.Printf("%.2f\n", rodVolume(3.9, 1.3))
}
