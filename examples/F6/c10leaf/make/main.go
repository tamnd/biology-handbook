// Make writes two small pictures of one leaf, on Monday and on
// Thursday, after a caterpillar has eaten. The leaf is made up:
// one letter is one pixel, g is green, m is the pale midrib.
package main

import (
	"image"
	"image/color"
	"image/png"
	"log"
	"os"
)

var monday = []string{
	"........................",
	"...........g............",
	"........gggggggg........",
	"......gggggggggggg......",
	".....gggggggggggggg.....",
	"....ggggggggggggggggg...",
	"mmmmmmmmmmmmmmmmmmmmgg..",
	"...ggggggggggggggggggg..",
	"....ggggggggggggggggg...",
	".....ggggggggggggggg....",
	"......gggggggggggg......",
	".......ggggggggg........",
	"..........gggg..........",
	"........................",
}

var thursday = []string{
	"........................",
	"...........g............",
	"...........ggggg........",
	"......g...gg..gggg......",
	".....gggggg....ggg......",
	"....gggggggg..gggg......",
	"mmmmmmmmmmmmmmmmmmmmgg..",
	"...ggggggggggggggggggg..",
	"....ggggggggggggggggg...",
	".....g..gggggg....gg....",
	"........gggggg..........",
	".......gggggg...........",
	"..........gggg..........",
	"........................",
}

// pixel gives each pixel a colour that differs a little from its
// neighbours, as in a photograph.
func pixel(letter rune, x, y int) color.RGBA {
	d := uint8((7*x + 5*y) % 23)
	switch letter {
	case 'g':
		return color.RGBA{50 + d, 110 + d, 40 + d, 255}
	case 'm':
		return color.RGBA{140 + d, 180 + d, 100 + d, 255}
	}
	return color.RGBA{230 + d, 229 + d, 222 + d, 255}
}

func write(name string, rows []string) error {
	p := image.NewRGBA(image.Rect(0, 0, len(rows[0]), len(rows)))
	for y, row := range rows {
		for x, letter := range row {
			p.SetRGBA(x, y, pixel(letter, x, y))
		}
	}
	file, err := os.Create(name)
	if err != nil {
		return err
	}
	if err := png.Encode(file, p); err != nil {
		return err
	}
	return file.Close()
}

func main() {
	if err := write("monday.png", monday); err != nil {
		log.Fatal(err)
	}
	if err := write("thursday.png", thursday); err != nil {
		log.Fatal(err)
	}
}
