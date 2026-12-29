// Dye reads the red value of six cups in one photograph, fits the
// calibration line and gives the strength of the sixth cup.
package main

import (
	"fmt"
	"image"
	_ "image/jpeg"
	_ "image/png"
	"log"
	"math"
	"os"
)

func openPicture(name string) (image.Image, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	defer file.Close()
	picture, _, err := image.Decode(file)
	return picture, err
}

// region mean-red

// meanRed gives the mean red value, 0 to 255, of a square.
func meanRed(p image.Image, left, top, side int) float64 {
	sum := 0.0
	for y := top; y < top+side; y++ {
		for x := left; x < left+side; x++ {
			red, _, _, _ := p.At(x, y).RGBA()
			sum += float64(red) / 257
		}
	}
	return sum / float64(side*side)
}

// endregion

func mean(xs []float64) (float64, error) {
	if len(xs) == 0 {
		return 0, fmt.Errorf("no values")
	}
	sum := 0.0
	for _, x := range xs {
		sum += x
	}
	return sum / float64(len(xs)), nil
}

func fitLine(xs, ys []float64) (slope, start float64, err error) {
	mx, errX := mean(xs)
	my, errY := mean(ys)
	if errX != nil || errY != nil || len(xs) != len(ys) {
		return 0, 0, fmt.Errorf("%d xs and %d ys", len(xs), len(ys))
	}
	top, bottom := 0.0, 0.0
	for i := range xs {
		dx := xs[i] - mx
		top += dx * (ys[i] - my)
		bottom += dx * dx
	}
	if bottom == 0 {
		return 0, 0, fmt.Errorf("all xs are equal, so no line")
	}
	slope = top / bottom
	return slope, my - slope*mx, nil
}

func main() {
	log.SetFlags(0)
	if len(os.Args) != 2 {
		log.Fatal("use: go run . PICTURE")
	}
	picture, err := openPicture(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	// region measure
	stock := []float64{0, 2, 4, 6, 8} // spoons of stock in 10
	left := []int{50, 162, 274, 386, 498, 610}
	blank := meanRed(picture, left[0], 50, 40)
	var absorbance []float64
	for i := range left {
		red := meanRed(picture, left[i], 50, 40)
		a := math.Log10(blank / red)
		absorbance = append(absorbance, a)
		fmt.Printf("cup %d: red %5.1f, absorbance %.3f\n", i+1, red, a)
	}
	slope, start, err := fitLine(stock, absorbance[:5])
	// endregion
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("line: %.4f for each spoon, start %.4f\n", slope, start)
	fmt.Printf("cup 6 holds %.2f spoons\n", (absorbance[5]-start)/slope)
}
