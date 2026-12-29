---
title: All points of the penguins
---

Back to the island. `readPenguins` from Chapter 7 reads the raw table and gives a slice of birds, and an axis places a value. So we can put all 342 birds on one sheet.

Each of the three species gets its own mark. In SVG a shape can be drawn around the point 0 and 0, and then be moved as a whole to its place. The map `mark` holds the three shapes:

```go file=examples/F6/c10penguins/main.go region=draw-birds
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
```

In each round `place` works out the two places of one bird, and `translate` moves the mark to them. The `opacity` 0.6 lets the paper shine through. The axes are made as in the last section, from 170 to 235 mm and from 2,500 to 6,500 g. Run the program `examples/F6/c10penguins`, which draws @fig:f6-10-all-penguins:

```text file=examples/F6/c10penguins/session.txt region=run
$ go run . penguins-raw.csv
342 birds drawn, 2 rows left out
68 birds share their place with another
$ grep -c "#1D4ED8" penguins.svg
152
```

Before you admire the picture, count. $342 + 2 = 344$ is the number of rows in the table. Then the terminal looks for lines of the file with the blue of the Adelie penguins. There are 152. But only 151 Adelie penguins have both numbers! Is one drawn twice? No. The legend in the corner shows one circle too, beside the name.

::: figure fig:f6-10-all-penguins {fig=f6-10-all-penguins width=1 alt="A scatter plot of 342 penguins, flipper length from 170 to 235 mm to the right and body mass from 2,500 to 6,500 g upwards. Blue circles for 151 Adelie and brown squares for 68 Chinstrap penguins form one cloud at the lower left. Teal triangles for 123 Gentoo penguins form a second cloud at the upper right, from 203 to 231 mm. In both clouds the points rise to the right."}
Every bird is one mark, as in the SVG file of your program. For the book they were drawn again from the same table [@gorman2014; @horst2020].
:::

This is a [[scatter-plot]], as you know it from F4. What do 342 points tell that a table of means does not?

- **There are two clouds.** The Gentoo penguins stand apart, with long flippers and large masses. The other two species share one cloud: by these two numbers you cannot tell an Adelie from a Chinstrap.
- **Inside each cloud the points rise.** As a rule, longer flippers go with a heavier bird.
- **The spread is wide.** At a flipper of \qty{190}{mm} there are light birds and heavy ones. The length does not fix the mass.

The mean mass of all 342 birds is \qty{4202}{g}. That height lies where both clouds thin out, and as a description of "a penguin" it misleads.

::: pitfall pit:f6-10-hidden-points
The program found that 68 birds share their place with another bird. The ruler was read to the nearest millimetre, and the scale to the nearest 25 or \qty{50}{g} [@gorman2014]. So one mark often covers another, and your picture shows fewer birds than you measured. With `opacity` two marks on top of each other look darker than one. Other remedies: smaller marks, or a small shift of each mark by chance, which you must tell the reader.
:::

Now change one line. Set the axis of the masses from 2500 to 0 at its low end, and predict the picture. The clouds become flatter, and the lowest two fifths of the paper stay empty. For points, an axis may begin near the smallest value, because the reader looks at the *place* of a point against the ticks. Bars have another rule, and @sec:the-same-data-badly-and-well tells why.

::: check chk:f6-10-count-the-triangles
You count the lines with `#0D9488`, the colour of the Gentoo penguins, in the SVG file. Which number do you expect? And for the Chinstrap penguins?
:::
