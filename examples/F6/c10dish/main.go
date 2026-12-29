// Dish draws a petri dish with its colonies as an SVG file.
package main

import (
	"fmt"
	"io"
	"log"
	"os"
)

// region draw-dish
type colony struct {
	x, y, r float64 // the centre and the radius in mm
}

func drawDish(w io.Writer, colonies []colony) {
	fmt.Fprintln(w, `<svg xmlns="http://www.w3.org/2000/svg"`,
		`viewBox="0 0 100 100">`)
	fmt.Fprintln(w, `<circle cx="50" cy="50" r="45"`,
		`fill="#EEF2F7" stroke="black"/>`)
	for _, c := range colonies {
		fmt.Fprintf(w, `<circle cx="%g" cy="%g"`, c.x, c.y)
		fmt.Fprintf(w, ` r="%g" fill="#B45309"/>`+"\n", c.r)
	}
	fmt.Fprintln(w, `</svg>`)
}

// endregion

func main() {
	// region main
	file, err := os.Create("dish.svg")
	if err != nil {
		log.Fatal(err)
	}
	drawDish(file, []colony{{32, 35, 6}, {64, 28, 3}, {58, 66, 9}})
	if err := file.Close(); err != nil {
		log.Fatal(err)
	}
	// endregion
}
