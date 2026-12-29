// Upside draws the growth of a bean plant, and draws it wrong:
// the program runs, and its picture stands on its head.
package main

import (
	"fmt"
	"io"
	"log"
	"os"
)

type reading struct {
	day    float64
	height float64 // height of the plant in mm
}

func place(v, lo, hi, from, to float64) float64 {
	return from + (v-lo)/(hi-lo)*(to-from)
}

// region draw
func drawPlant(w io.Writer, readings []reading) {
	for _, r := range readings {
		x := place(r.day, 0, 8, 60, 300)
		y := place(r.height, 0, 160, 40, 200)
		fmt.Fprintf(w, `<circle cx="%g" cy="%g"`, x, y)
		fmt.Fprintln(w, ` r="4"/>`)
		fmt.Printf("day %g: %3g mm high, y = %g\n",
			r.day, r.height, y)
	}
}

// endregion

func main() {
	file, err := os.Create("bean.svg")
	if err != nil {
		log.Fatal(err)
	}
	fmt.Fprintln(file, `<svg xmlns="http://www.w3.org/2000/svg"`,
		`viewBox="0 0 320 240">`)
	drawPlant(file, []reading{{2, 5}, {4, 30}, {6, 90}, {8, 150}})
	fmt.Fprintln(file, `</svg>`)
	if err := file.Close(); err != nil {
		log.Fatal(err)
	}
}
