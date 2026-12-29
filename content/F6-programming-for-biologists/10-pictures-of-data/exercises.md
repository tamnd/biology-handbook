---
title: Exercises
---

Say first what a picture will look like, then open it. Three stars are a small project.

::: exercise exr:f6-10-place-by-hand {level=1 kind=computation}
An axis goes from 0 to \qty{50}{mm} of rain and lies on the paper from step 40 to step 240.

1. Where do 0, 10, 25 and 50 mm stand?
2. A dot stands at step 200. How much rain is that?
3. The axis is turned upwards, with 0 at step 240 and 50 at step 40. Where does 10 mm stand now?
:::

::: exercise exr:f6-10-draw-the-lines {level=1 kind=context}
Be the machine. Draw this picture on squared paper.

`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30">`

`<circle cx="10" cy="20" r="5"/>`

`<circle cx="30" cy="5" r="5"/>`

`<circle cx="38" cy="20" r="5"/>`

`</svg>`

1. Which circle is highest on the page?
2. Which circle is cut off by the edge, and how much of its width is lost?
:::

::: exercise exr:f6-10-read-the-cloud {level=1 kind=data}
Look at @fig:f6-10-all-penguins.

1. A penguin of unknown species has a flipper of 220 mm and a mass of 5,300 g. Which species is it, most likely?
2. Another one has 192 mm and 3,700 g. What can you say, and what not?
3. How heavy is the heaviest bird, and which species is it?
:::

::: exercise exr:f6-10-fifteen-times {level=1 kind=context}
A friend looks at panel (a) of @fig:f6-10-badly-and-well and says: "Gentoo penguins weigh about 15 times as much as Adelie penguins."

1. Which numbers in the picture show that this is wrong?
2. What did your friend compare?
3. Write one true sentence with the word "times".
:::

::: exercise exr:f6-10-memory-of-a-photo {level=1 kind=estimation}
A phone takes a photograph that is 4,000 pixels wide and 3,000 pixels high. Each pixel has three values, and each value takes one byte.

1. How many bytes are that?
2. The SVG file of the penguins has 34,340 bytes. How many times as large is the photograph?
3. The JPEG file of the photograph has 4 million bytes. Which share of the bytes is left? What was given up?
:::

::: exercise exr:f6-10-one-value-axis {level=2 kind=context}
A program takes the smallest and the largest flipper as the ends of its axis. One day only one penguin was measured. Here the program prints the place of its flipper of 181 mm, and then the place of 190 mm on the same axis:

```text file=examples/F6/c10nan/session.txt region=run
$ go run .
x = NaN
x = +Inf
```

1. Which division gives the first result, and which one the second?
2. The program goes on and writes the SVG file. What will you see in the browser?
3. What should `place` do in this case? (Chapter 4, Functions.)
:::

::: exercise exr:f6-10-missing-tick {level=2 kind=computation}
An axis for the length of small seeds needs ticks at 0.0, 0.1, 0.2 and 0.3 mm. This loop should give them:

```go file=examples/F6/c10ticks/main.go region=fault
step := 0.1
for v := 0.0; v <= 0.3; v += step {
    fmt.Printf("tick at %.1f\n", v)
}
```

```text file=examples/F6/c10ticks/session.txt region=run
$ go run .
tick at 0.0
tick at 0.1
tick at 0.2
```

1. The last tick is missing. Which fact from Chapter 2, Names and numbers, explains it?
2. Is `v < 0.35` a good repair for each axis?
3. Write a loop that counts whole numbers, and makes the tick from the whole number.
:::

::: exercise exr:f6-10-text-picture {level=2 kind=data}
Another person wrote these lines. `strings.Repeat("*", 3)` gives `***`.

```go file=examples/F6/c10heavy/main.go region=picture
count := map[int]int{}
for _, b := range birds {
    if b.species == "Gentoo" {
        count[int(b.mass)/500]++
    }
}
for k := 7; k <= 12; k++ {
    fmt.Printf("%4d %s\n", k*500, strings.Repeat("*", count[k]))
}
```

1. What does `int(b.mass)/500` give for birds of 4,750 g and of 5,000 g?
2. What does the program print for each round of the last loop? Which kind of graph from F4 is this?
3. The numbers behind the stars are 1, 15, 40, 34, 29 and 4. Do they fit the number of Gentoo penguins?
4. What does the program do with a bird of 6,600 g? Which line would you change?
:::

::: exercise exr:f6-10-rule-for-green {level=2 kind=context}
`countGreen` gives a wrong number for these three photographs. Say in which direction, and what you would do.

1. The leaf lies on a green tablecloth.
2. Half of the leaf lies in the shadow of your hand. There the values of all three colours fall to a quarter.
3. In the second photograph the camera was closer to the leaf.
:::

::: exercise exr:f6-10-ruler-error {level=2 kind=estimation}
You measure how many millimetres one pixel shows, and read 3.3 mm in place of the true 3.0 mm.

1. By what percentage is the length of one pixel too large?
2. Which area does Monday's leaf get, and by what percentage is it too large?
3. Is the share of the leaf that was eaten wrong as well?
:::

::: exercise exr:f6-10-beyond-the-line {level=2 kind=data}
A cup of unknown strength gives the absorbance 0.90. The line of @fig:f6-10-dye-line has the slope 0.0605 for each spoon and the start 0.0008.

1. Which number of spoons does the line give?
2. Why should you not write this number down as a result?
3. How do you change the cup, so that you can measure it with the same line?
:::

::: exercise exr:f6-10-shadow-on-one-side {level=2 kind=context}
The shadow of a cupboard lies on cups 4, 5 and 6. In the shadow each red value is 0.8 times as large as in the light.

1. By how much is the absorbance of these three cups too large? You may use $\log_{10} 0.8 = -0.097$.
2. Does the line of the five known cups become steeper or flatter?
3. How could you arrange the cups in the five repeats, so that a shadow does not always fall on the strong ones?
:::

::: exercise exr:f6-10-strip-plot {level=3 kind=computation}
Write the program for panel (c) of @fig:f6-10-badly-and-well, with all three species and a short line at each mean.

1. Plan it on paper. Which axis do you need, and where do the three columns stand?
2. Birds of equal mass would cover each other. Move each mark a little to the side, for example by its number in the slice.
3. Check the number of marks, and the place of one bird by hand.
:::

::: exercise exr:f6-10-log-axis {level=3 kind=derivation}
A culture of bacteria grows from 100 to 100,000 cells. On an axis like ours it looks flat for most of the time. On a logarithmic axis equal steps on the paper stand for equal factors.

1. Let the share of the way be $s = \ln(v / a) / \ln(b / a)$, where $a$ is the value at the low end and $b$ the value at the high end. Show that $s = 0$ for $v = a$ and $s = 1$ for $v = b$.
2. Show that a tenfold larger $v$ always adds the same amount to $s$. Which amount is it here?
3. Change `place` into a function `placeLog`, and test it with 100, 1,000, 10,000 and 100,000 cells on an axis from 200 to 50 on the paper.
4. Which values can this axis not show?
:::

::: exercise exr:f6-10-picture-of-your-own {level=3 kind=data}
Draw a picture of data of your own, with a program from the first line to the last. Take something that is easy to measure and shows no other person, such as the length and the width of twenty leaves.

1. Say in one sentence which question the picture answers.
2. Write the table as a CSV file, with the units in its first line.
3. Write the program with two axes, all points and the units.
4. Go through the seven questions of @sec:the-same-data-badly-and-well, and write down what you changed.
:::
