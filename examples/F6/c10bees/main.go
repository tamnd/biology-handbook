// Bees draws the visits of bees to a bush as squares, darker for
// more visits. The counts are made up.
package main

import (
	"fmt"
	"io"
	"log"
	"os"
)

func place(v, lo, hi, from, to float64) float64 {
	return from + (v-lo)/(hi-lo)*(to-from)
}

// region shade

// shade gives a colour between light blue for 0 visits and dark
// blue for most visits.
func shade(visits, most float64) string {
	red := place(visits, 0, most, 239, 30)
	green := place(visits, 0, most, 246, 58)
	blue := place(visits, 0, most, 255, 138)
	return fmt.Sprintf("rgb(%.0f %.0f %.0f)", red, green, blue)
}

// endregion

// Each row is a day, each number the visits in one hour, from
// 8 o'clock to 17 o'clock.
var visits = [][]float64{
	{2, 5, 9, 14, 18, 20, 19, 15, 9, 4},
	{1, 4, 8, 12, 17, 19, 18, 13, 8, 3},
	{0, 0, 1, 2, 3, 2, 1, 0, 0, 0},
	{1, 3, 7, 13, 16, 18, 17, 14, 7, 2},
	{2, 6, 11, 15, 19, 20, 18, 16, 10, 5},
}

func drawBees(w io.Writer) {
	fmt.Fprintln(w, `<svg xmlns="http://www.w3.org/2000/svg"`,
		`viewBox="0 0 220 120">`)
	for i, day := range visits {
		for j, v := range day {
			fmt.Fprintf(w, `<rect x="%d" y="%d" width="20" height="20"`,
				10+20*j, 10+20*i)
			fmt.Fprintf(w, ` fill="%s"/>`+"\n", shade(v, 20))
		}
	}
	fmt.Fprintln(w, `</svg>`)
}

func main() {
	for _, v := range []float64{0, 10, 20} {
		fmt.Printf("%2g visits: %s\n", v, shade(v, 20))
	}
	file, err := os.Create("bees.svg")
	if err != nil {
		log.Fatal(err)
	}
	drawBees(file)
	if err := file.Close(); err != nil {
		log.Fatal(err)
	}
}
