package main

import (
	"image"
	"image/color"
	"testing"
)

func TestAgainKeepsSizeAndPlainColour(t *testing.T) {
	p := image.NewRGBA(image.Rect(0, 0, 16, 16))
	for y := range 16 {
		for x := range 16 {
			p.SetRGBA(x, y, color.RGBA{50, 120, 40, 255})
		}
	}
	q, err := again(p, 90)
	if err != nil {
		t.Fatal(err)
	}
	if q.Bounds() != p.Bounds() || countGreen(q) != 256 {
		t.Errorf("%v with %d green pixels", q.Bounds(), countGreen(q))
	}
}
