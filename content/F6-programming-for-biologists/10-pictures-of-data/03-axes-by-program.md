---
title: Axes by program
---

A bean plant comes out of the soil. On day 2 it is 5 mm high, on day 4 it is 30 mm, on day 6 it is 90 mm, and on day 8 it is 150 mm (an example with made-up numbers). With `place` and circles the picture is a loop of a few lines. The program also prints the numbers:

```go file=examples/F6/c10upside/main.go region=draw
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
```

```text file=examples/F6/c10upside/session.txt region=run
$ go run .
day 2:   5 mm high, y = 45
day 4:  30 mm high, y = 70
day 6:  90 mm high, y = 130
day 8: 150 mm high, y = 190
```

No error, and the numbers go up. But the picture is panel (a) of @fig:f6-10-bean-three-ways. The plant seems to shrink into the ground. Why? A point with a large `y` stands *low* on the page.

::: figure fig:f6-10-bean-three-ways {fig=f6-10-bean-three-ways width=1 alt="Three panels with the same four measurements of a bean plant. Panel a: four dots go down to the right. Panel b: the dots go up to the right. Panel c: the same rising dots with an axis time, days from 0 to 8 and an axis height, mm from 0 to 150, and a bean plant."}
Four measurements, three pictures. Only panel (c) can be read by a person who has not seen the plant.
:::

The repair is the trick of @sec:from-number-to-place-on-paper. The low end of the axis gets the larger place: `place(r.height, 0, 160, 200, 40)`. Now \qty{5}{mm} stands at 195, near the bottom, and \qty{150}{mm} at 50, near the top. That is panel (b).

Panel (b) is still not a picture of data. Is the last dot at 150 mm or at 150 cm? Was it a week or a year? An axis needs four things: a line, ticks, the numbers at the ticks, and words that say what was measured and in which unit. We put all of it into one struct:

```go file=examples/F6/c10bean/axis.go region=axis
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
```

The function `place` is the old one. It only takes the numbers from the axis now, so that nobody can mix up their order. For the bean the two axes are:

```go file=examples/F6/c10bean/main.go region=axes
x := axis{"time, days", 0, 8, 60, 300, []float64{0, 2, 4, 6, 8}}
y := axis{"height, mm", 0, 160, 200, 40, []float64{0, 50, 100, 150}}
```

The second line says: height in mm, from 0 to 160, at the places 200 to 40. The upside-down paper is dealt with here, once.

To draw an axis is a loop over its ticks. This is the horizontal one:

```go file=examples/F6/c10bean/axis.go region=ticks
for _, v := range x.ticks {
    px := place(x, v)
    drawLine(w, px, y.from, px, y.from+5)
    drawText(w, px, y.from+18, "middle", fmt.Sprint(v))
}
```

The machine asks `place` where the tick stands, draws a short line of 5 units downwards, and writes the number under it. `drawLine` and `drawText` are two small functions of the same file, and each writes one line of SVG. `"middle"` says that the middle of the word stands at this place, and `fmt.Sprint` makes a text from a number. The whole program is `examples/F6/c10bean` in the files of this handbook.

Three to six ticks are enough for most pictures. Choose round numbers, such as 0, 50 and 100.

::: check chk:f6-10-what-is-missing
A picture shows the growth of a plant. The axis upwards has the numbers 0, 5, 10 and 15 and the word "growth". The axis to the right has "days". Which question can the reader not answer?
:::
