// Penguins draws each penguin of the raw table as one mark: its
// flipper length to the right, its body mass upwards.
package main

import (
	"fmt"
	"io"
	"log"
	"os"
)

// region draw-birds

// mark holds one shape and one colour for each species, drawn
// around the point (0, 0).
var mark = map[string]string{
	"Adelie":    `<circle r="3" fill="#1D4ED8"/>`,
	"Chinstrap": `<path d="M-3 -3 h6 v6 h-6 z" fill="#B45309"/>`,
	"Gentoo":    `<path d="M0 -4 l4 7 h-8 z" fill="#0D9488"/>`,
}

func drawBirds(w io.Writer, birds []penguin, x, y axis) {
	for _, bird := range birds {
		px, py := place(x, bird.flipper), place(y, bird.mass)
		fmt.Fprint(w, `<g opacity="0.6" transform=`)
		fmt.Fprintf(w, `"translate(%.1f %.1f)">`, px, py)
		fmt.Fprintln(w, mark[bird.species]+`</g>`)
	}
}

// endregion

// drawKey names the three marks in the upper left corner.
func drawKey(w io.Writer, x, y float64) {
	for i, species := range []string{"Adelie", "Chinstrap", "Gentoo"} {
		py := y + 18*float64(i)
		fmt.Fprintf(w, `<g transform="translate(%g %g)">`, x, py)
		fmt.Fprintln(w, mark[species]+`</g>`)
		drawText(w, x+10, py+4, "start", species)
	}
}

func drawPicture(w io.Writer, birds []penguin) {
	// region axes
	x := axis{"flipper length, mm", 170, 235, 60, 385,
		[]float64{170, 180, 190, 200, 210, 220, 230}}
	y := axis{"body mass, g", 2500, 6500, 300, 40,
		[]float64{3000, 4000, 5000, 6000}}
	// endregion
	fmt.Fprintln(w, `<svg xmlns="http://www.w3.org/2000/svg"`,
		`viewBox="0 0 400 350" font-size="13" font-family="sans-serif">`)
	drawAxes(w, x, y)
	drawBirds(w, birds, x, y)
	drawKey(w, 80, 60)
	fmt.Fprintln(w, `</svg>`)
}

// crowded counts the birds that share their place on the paper
// with at least one other bird.
func crowded(birds []penguin) int {
	at := map[[2]float64]int{}
	for _, bird := range birds {
		at[[2]float64{bird.flipper, bird.mass}]++
	}
	n := 0
	for _, k := range at {
		if k > 1 {
			n += k
		}
	}
	return n
}

func main() {
	log.SetFlags(0)
	if len(os.Args) != 2 {
		log.Fatal("use: go run . FILE.csv")
	}
	birds, skipped, err := readPenguins(os.Args[1])
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(len(birds), "birds drawn,", len(skipped), "rows left out")
	fmt.Println(crowded(birds), "birds share their place with another")
	file, err := os.Create("penguins.svg")
	if err != nil {
		log.Fatal(err)
	}
	drawPicture(file, birds)
	if err := file.Close(); err != nil {
		log.Fatal(err)
	}
}
