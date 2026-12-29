// Make writes five made-up photographs of six cups with blue dye.
// Five cups hold 0, 2, 4, 6 and 8 spoons of stock in 10 spoons,
// and the sixth holds 5. It uses chance (Chapter 11) for the
// errors of the spoon, of the light and of the camera.
package main

import (
	"fmt"
	"image"
	"image/color"
	"image/png"
	"log"
	"math"
	"math/rand/v2"
	"os"
)

func main() {
	for photo := 1; photo <= 5; photo++ {
		dice := rand.New(rand.NewPCG(uint64(photo), 10))
		light := 0.88 + 0.12*dice.Float64()
		spoons := []float64{0, 2, 4, 6, 8, 5}
		for i := range spoons {
			if i > 0 {
				spoons[i] += 0.12 * dice.NormFloat64()
			}
		}
		p := image.NewRGBA(image.Rect(0, 0, 700, 140))
		for y := range 140 {
			for x := range 700 {
				red, green, blue := 238.0, 238.0, 235.0
				for i, s := range spoons {
					if math.Hypot(float64(x-70-112*i), float64(y-70)) < 45 {
						red *= math.Pow(10, -0.060*s)
						green *= math.Pow(10, -0.022*s)
						blue *= math.Pow(10, -0.004*s)
					}
				}
				part := func(v float64) uint8 {
					v = v*light + 4*dice.NormFloat64()
					return uint8(min(255, max(0, v)))
				}
				p.SetRGBA(x, y, color.RGBA{part(red), part(green), part(blue), 255})
			}
		}
		file, err := os.Create(fmt.Sprintf("cups%d.png", photo))
		if err != nil {
			log.Fatal(err)
		}
		if err := png.Encode(file, p); err != nil {
			log.Fatal(err)
		}
		if err := file.Close(); err != nil {
			log.Fatal(err)
		}
	}
}
