// Leaf counts the green pixels of pictures of a leaf.
package main

import (
	"fmt"
	"image"
	_ "image/jpeg"
	_ "image/png"
	"log"
	"os"
)

// region open
func openPicture(name string) (image.Image, error) {
	file, err := os.Open(name)
	if err != nil {
		return nil, err
	}
	defer file.Close()
	picture, _, err := image.Decode(file)
	return picture, err
}

// endregion

// region count-green

// countGreen counts the pixels whose green value stands well
// above their red and their blue value.
func countGreen(picture image.Image) int {
	n := 0
	size := picture.Bounds()
	for y := size.Min.Y; y < size.Max.Y; y++ {
		for x := size.Min.X; x < size.Max.X; x++ {
			r, g, b, _ := picture.At(x, y).RGBA()
			if g > r+6000 && g > b+6000 {
				n++
			}
		}
	}
	return n
}

// endregion

func main() {
	const pixelArea = 9 // one pixel shows 3 mm x 3 mm of the leaf
	for _, name := range os.Args[1:] {
		picture, err := openPicture(name)
		if err != nil {
			log.Fatal(err)
		}
		n := countGreen(picture)
		fmt.Printf("%-12s %3d green pixels, %4d mm²\n", name, n, n*pixelArea)
	}
}
