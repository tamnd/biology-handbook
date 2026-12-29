package main

import (
	"fmt"
	"math"
)

func ballSizes(widthMicro float64) (float64, float64) {
	surface := math.Pi * widthMicro * widthMicro
	volume := surface * widthMicro / 6
	return surface, volume
}

// row prints one line of the table: the width in µm, the
// surface for each µm³ of volume, and the name.
func row(name string, widthMicro float64) {
	surface, volume := ballSizes(widthMicro)
	fmt.Printf("%v  %.4f  %s\n",
		widthMicro, surface/volume, name)
}

func main() {
	row("ribosome", 0.025)
	row("round bacterium", 1)
	row("yeast", 5)
	row("human egg", 120)
	row("frog egg", 1250)
}
