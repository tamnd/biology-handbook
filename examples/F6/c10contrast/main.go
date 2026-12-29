// Contrast says how well a colour stands out from white paper.
package main

import (
	"fmt"
	"math"
)

type colour struct {
	name    string
	r, g, b float64 // red, green and blue, from 0 to 255
}

// light turns one part of a colour into its share of light, from
// 0 to 1. The numbers are those of the sRGB standard.
func light(part float64) float64 {
	s := part / 255
	if s <= 0.04045 {
		return s / 12.92
	}
	return math.Pow((s+0.055)/1.055, 2.4)
}

// region luminance

// luminance is 0 for black and 1 for white. Green counts most.
func luminance(c colour) float64 {
	return 0.2126*light(c.r) + 0.7152*light(c.g) + 0.0722*light(c.b)
}

// endregion

// contrast compares the colour with white paper, from 1 to 21.
func contrast(c colour) float64 {
	return (1 + 0.05) / (luminance(c) + 0.05)
}

func main() {
	for _, c := range []colour{
		{"blue", 0x1D, 0x4E, 0xD8}, {"brown", 0xB4, 0x53, 0x09},
		{"teal", 0x0D, 0x94, 0x88}, {"yellow", 0xFF, 0xE1, 0x4D},
	} {
		fmt.Printf("%-6s luminance %.3f, contrast %4.1f\n",
			c.name, luminance(c), contrast(c))
	}
}
