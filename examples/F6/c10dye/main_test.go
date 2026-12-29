package main

import (
	"image"
	"image/color"
	"math"
	"testing"
)

func TestMeanRed(t *testing.T) {
	p := image.NewRGBA(image.Rect(0, 0, 4, 4))
	for y := range 4 {
		for x := range 4 {
			p.SetRGBA(x, y, color.RGBA{uint8(10 * x), 200, 200, 255})
		}
	}
	if got := meanRed(p, 1, 1, 2); got != 15 {
		t.Errorf("got %g, want 15", got)
	}
}

func TestFitLine(t *testing.T) {
	slope, start, err := fitLine([]float64{0, 2, 4}, []float64{1, 5, 9})
	if err != nil || math.Abs(slope-2) > 1e-12 || math.Abs(start-1) > 1e-12 {
		t.Errorf("got %g, %g, %v", slope, start, err)
	}
}
