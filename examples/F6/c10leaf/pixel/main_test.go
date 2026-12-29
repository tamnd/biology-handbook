package main

import (
	"image/color"
	"testing"
)

// RGBA gives 0 to 65535, and 65535 is 255 times 257, so a whole
// division by 257 gives back the value from 0 to 255.
func TestScaleOfRGBA(t *testing.T) {
	for v := range 256 {
		r, _, _, _ := color.RGBA{uint8(v), 0, 0, 255}.RGBA()
		if r != uint32(v)*257 || r/257 != uint32(v) {
			t.Errorf("%d became %d", v, r)
		}
	}
}
