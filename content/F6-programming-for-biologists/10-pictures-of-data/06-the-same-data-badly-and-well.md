---
title: The same data badly and well
---

A newspaper wants a small picture: "Gentoo penguins are heavier than Adelie penguins." You know the means from Chapter 7: 3,700.7 g and 5,076.0 g. The drawing office sends you two bars, and the bar of the Gentoo is a tower beside a kerb. What happened? The axis begins at 3,600 g.

This small program works out both versions, on paper where 100 g take 1 mm:

```text file=examples/F6/c10cutaxis/session.txt region=run
$ go run .
axis from    0 g: bars of 37.0 and 50.8 mm,  1.4 times
axis from 3600 g: bars of  1.0 and 14.8 mm, 14.7 times
```

The Gentoo is 1.4 times as heavy, and the axis from 3,600 g makes its bar 14.7 times as long. All tick numbers are correct, and still the picture deceives. In a bar the eye compares *lengths*, and a length has a meaning only when it begins at zero.

A bar says "so much of it", and it must begin at zero. A point says "here", and its axis may begin near the data. @fig:f6-10-badly-and-well shows both.

::: figure fig:f6-10-badly-and-well {fig=f6-10-badly-and-well width=1 alt="Body mass of Adelie and Gentoo penguins in three panels. Panel a: two bars on an axis from 3,600 g, a stub and a tower. Panel b: two bars on an axis from 0, one a bit longer than the other. Panel c: 151 Adelie and 123 Gentoo penguins as points in two columns that overlap, with a short line at each mean."}
One data set, three messages. Panel (a) is false, panel (b) is true and says little, and panel (c) shows the birds. Only in (c) can you see that some Adelie penguins are heavier than some Gentoo penguins.
:::

Panel (b) of @fig:f6-10-badly-and-well is honest, but look at what it hides. How many birds are behind each bar? How far do they spread? Two bars hold two numbers, and we have 274 birds. When there is room for each point, draw each point, and mark the mean with a short line.

Tracey Weissgerber and co-workers looked at 703 research papers in leading journals of physiology. In 85.6 percent of them they found a bar graph for measured amounts, and in 13.4 percent a graph that shows each value [@weissgerber2015]. Behind the same bar can stand an even cloud, two separate groups, or one strange animal.

Before a picture of data leaves your desk, go through this list.

1. Does each axis say what was measured, and in which unit?
2. Do bars begin at zero? If an axis of points does not, are the tick numbers easy to see?
3. Can I see each living thing? If not, does the picture say how many there are?
4. Do two marks hide each other?
5. Does the picture work without its colours?
6. Do two pictures that belong side by side have the same axis?
7. Do the words under it say where the data come from, and what was left out?
