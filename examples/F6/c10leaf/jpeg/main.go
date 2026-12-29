// Jpeg saves the leaf in the JPEG format and counts again.
package main

import (
	"bytes"
	"fmt"
	"image"
	"image/jpeg"
	_ "image/png"
	"log"
	"os"
)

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

// again saves the picture as a JPEG file and reads it back.
func again(picture image.Image, quality int) (image.Image, error) {
	var file bytes.Buffer
	err := jpeg.Encode(&file, picture, &jpeg.Options{Quality: quality})
	if err != nil {
		return nil, err
	}
	return jpeg.Decode(&file)
}

func main() {
	file, err := os.Open("monday.png")
	if err != nil {
		log.Fatal(err)
	}
	defer file.Close()
	picture, _, err := image.Decode(file)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("PNG:             ", countGreen(picture), "green pixels")
	for _, quality := range []int{90, 50, 10} {
		copied, err := again(picture, quality)
		if err != nil {
			log.Fatal(err)
		}
		fmt.Printf("JPEG, quality %d: %d green pixels\n",
			quality, countGreen(copied))
	}
}
