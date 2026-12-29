// Bean draws the growth of a bean plant with axes.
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

func drawPlant(w io.Writer, readings []reading) {
	// region axes
	x := axis{"time, days", 0, 8, 60, 300, []float64{0, 2, 4, 6, 8}}
	y := axis{"height, mm", 0, 160, 200, 40, []float64{0, 50, 100, 150}}
	// endregion
	fmt.Fprintln(w, `<svg xmlns="http://www.w3.org/2000/svg"`,
		`viewBox="0 0 320 250" font-size="13" font-family="sans-serif">`)
	drawAxes(w, x, y)
	for _, r := range readings {
		px, py := place(x, r.day), place(y, r.height)
		fmt.Fprintf(w, `<circle cx="%g" cy="%g" r="4"/>`+"\n", px, py)
	}
	fmt.Fprintln(w, `</svg>`)
}

func main() {
	file, err := os.Create("bean.svg")
	if err != nil {
		log.Fatal(err)
	}
	drawPlant(file, []reading{{2, 5}, {4, 30}, {6, 90}, {8, 150}})
	if err := file.Close(); err != nil {
		log.Fatal(err)
	}
}
