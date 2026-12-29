---
title: A picture made of words
---

After a day in the warm, three colonies of bacteria have grown on the jelly of a petri dish. You could take a photograph. You could also say in words what you see: the dish is a circle, 90 mm wide, with three brown spots, here, there and there. If you say it precisely enough, a computer can draw it.

There is a language for that. It is called SVG, from the words "scalable vector graphics", and each web browser can read it. This is the dish, written by hand (an example with made-up numbers):

```text file=examples/F6/c10dish/session.txt region=by-hand
$ cat by-hand.svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<circle cx="50" cy="50" r="45" fill="#EEF2F7" stroke="black"/>
<circle cx="32" cy="35" r="6" fill="#B45309"/>
<circle cx="64" cy="28" r="3" fill="#B45309"/>
<circle cx="58" cy="66" r="9" fill="#B45309"/>
</svg>
```

The four numbers of the `viewBox` say that the paper starts at 0 and 0 and is 100 units wide and 100 units high. Here one unit stands for one millimetre. `cx` and `cy` give the centre and `r` the radius. `fill` is the colour inside, and `stroke` is the colour of the line around.

One rule is not what you learned at school. The point 0 and 0 is the *top* left corner. `x` grows to the right, and `y` grows *downwards* [@mdnsvg2026]. So a larger `cy` stands lower on the page.

Now be the machine, and draw the four circles on squared paper. Where does the largest colony lie, seen from the middle of the dish? Compare your drawing with stop 2 in @fig:f6-10-chapter-map.

::: definition def:f6-10-vector-graphic (Vector graphic) {lean="none: a term of file formats, not a statement of mathematics"}
A **vector graphic** is a picture that is kept as a list of shapes, each with its places, sizes and colours. The program that shows it draws the shapes again for each size, so a line stays sharp when you enlarge it.
:::

Three colonies are soon written by hand. For three hundred we need a loop, and for a loop the colonies must stand in a slice:

```go file=examples/F6/c10dish/main.go region=draw-dish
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
```

Three things are new here.

- `fmt.Fprintln` and `fmt.Fprintf` do the same as `Println` and `Printf`, but they first take the place to which the text goes, here `w`.
- The type of `w` is `io.Writer`. It means: anything that takes text. A file is one, and the terminal is another.
- The text between two back quotes is taken as it stands, with all its quotation marks. The verb `%g` writes a number with no more digits than it needs: `6` and not `6.000000`.

In `func main` you make the file with `os.Create("dish.svg")`, call `drawDish(file, ...)` with the three colonies, and close the file, as in Chapter 7. Then you open `dish.svg` in a browser. The program `cmp` of the terminal compares two files letter by letter:

```text file=examples/F6/c10dish/session.txt region=run
$ go run .
$ cmp by-hand.svg dish.svg && echo the same text
the same text
```

::: pitfall pit:f6-10-empty-picture
You open the file and see an empty page. The browser gives no message, because it leaves out what it cannot read. The two most frequent reasons: a quotation mark or the sign `/>` is missing in one of your lines, or the shapes lie outside the `viewBox`. Open the SVG file with your text editor and read it.
:::

Now change one line. Write `viewBox="0 0 200 200"` in place of `0 0 100 100` and predict the picture before you look. The circles keep their numbers, but the paper is twice as wide and high. So the dish fills only the upper left quarter.

::: check chk:f6-10-fourth-colony
The dish ends at the bottom at `x` 50 and `y` 95. A fourth colony with a radius of 4 mm grows there, and its centre is 10 mm above this lowest point. Write its line of SVG.
:::
