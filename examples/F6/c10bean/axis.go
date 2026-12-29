package main

import (
	"fmt"
	"io"
)

// region axis

// An axis ties a range of values to a stretch of the paper.
type axis struct {
	name     string    // what was measured, and its unit
	lo, hi   float64   // the values at its two ends
	from, to float64   // the places of these two values
	ticks    []float64 // the values that get a tick and a number
}

func place(a axis, v float64) float64 {
	return a.from + (v-a.lo)/(a.hi-a.lo)*(a.to-a.from)
}

// endregion

func drawLine(w io.Writer, x1, y1, x2, y2 float64) {
	fmt.Fprintf(w, `<line x1="%g" y1="%g" x2="%g" y2="%g"`, x1, y1, x2, y2)
	fmt.Fprintln(w, ` stroke="black"/>`)
}

// drawText writes words at a place. Its anchor says which part
// of the words stands there: "start", "middle" or "end".
func drawText(w io.Writer, x, y float64, anchor, words string) {
	fmt.Fprintf(w, `<text x="%g" y="%g"`, x, y)
	fmt.Fprintf(w, ` text-anchor="%s">%s</text>`+"\n", anchor, words)
}

func drawAxes(w io.Writer, x, y axis) {
	drawLine(w, x.from, y.from, x.to, y.from)
	drawLine(w, x.from, y.from, x.from, y.to)
	// region ticks
	for _, v := range x.ticks {
		px := place(x, v)
		drawLine(w, px, y.from, px, y.from+5)
		drawText(w, px, y.from+18, "middle", fmt.Sprint(v))
	}
	// endregion
	for _, v := range y.ticks {
		py := place(y, v)
		drawLine(w, x.from-5, py, x.from, py)
		drawText(w, x.from-9, py+4, "end", fmt.Sprint(v))
	}
	drawText(w, (x.from+x.to)/2, y.from+36, "middle", x.name)
	drawText(w, x.from, y.to-12, "middle", y.name)
}
