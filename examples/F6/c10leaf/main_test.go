package main

import (
	"image"
	"image/color"
	"testing"
)

func TestCountGreen(t *testing.T) {
	p := image.NewRGBA(image.Rect(0, 0, 3, 2))
	for i := range p.Pix {
		p.Pix[i] = 255
	}
	if n := countGreen(p); n != 0 {
		t.Errorf("white paper: %d green pixels", n)
	}
	p.SetRGBA(1, 1, color.RGBA{50, 120, 40, 255})
	p.SetRGBA(2, 0, color.RGBA{50, 120, 40, 255})
	if n := countGreen(p); n != 2 {
		t.Errorf("got %d green pixels, want 2", n)
	}
}
