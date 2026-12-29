// Pixel prints the colour of three pixels of a picture.
package main

import (
	"fmt"
	"image"
	_ "image/png"
	"log"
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

func main() {
	picture, err := openPicture("monday.png")
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("size:", picture.Bounds().Max)
	// region look
	for _, at := range []image.Point{{0, 0}, {9, 4}, {9, 6}} {
		r, g, b, _ := picture.At(at.X, at.Y).RGBA()
		fmt.Println(at, "raw", r, g, b, "or", r/257, g/257, b/257)
	}
	// endregion
}
