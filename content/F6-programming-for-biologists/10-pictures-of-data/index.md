---
title: Pictures of data
---

::: figure fig:f6-10-opening-plate {fig=f6-10-opening-plate width=1 alt="A penguin in profile, with a ruler along one flipper and a spring scale beside it. Two cards carry 181 mm and 3,750 g. An arrow leads to a sheet with two axes, flipper length to the right and body mass upwards. One large blue circle stands at 181 mm and 3,750 g, joined to both axes by dashed lines, among 341 small pale dots."}
One bird, two numbers, one point. The first penguin of the table has a flipper of 181 mm and a mass of 3,750 g [@gorman2014]. Each pale dot is another bird that was measured in the same way.
:::

On an island near the coast of Antarctica, a penguin sits on its egg. People lift it off with care. They lay a ruler along its right flipper, and they hang the bird in a bag from a spring scale. They write down two numbers, put the penguin back on its nest, and go on to the next one. They did this for three summers in a row [@gorman2014].

You know the table that came out of this work from Chapter 7, Files and tables. It has 342 birds with both numbers. No person can see in such a table whether birds with long flippers are heavy birds.

Now give each bird a place on a sheet of paper: the longer the flipper, the further to the right, and the heavier the bird, the higher up. That is @fig:f6-10-opening-plate. All the numbers are still there, and your eye takes them in at once.

In this chapter you write the program that draws this picture. You need no new tool for it, because a picture can be a text that you write line by line. At the end you turn the road round, and get numbers out of a photograph of six cups. How does a number find its place in a picture, and how does a picture deceive?

## Goals

After this chapter you can:

- turn a measured value into a place on the paper, by hand and with a function;
- write a picture as an SVG file from a Go program, with marks, axes, ticks and units;
- draw every point of a data set, and notice the points that hide other points;
- choose shapes and colours that work for each reader;
- find what is wrong with a picture of data, and repair it;
- read the colours of a photograph as numbers, and measure the strength of a dye with them.

## Are you ready?

The answers are at the start of the solutions.

::: check chk:f6-10-ready
1. What are the parts of the struct `penguin`, and what does `birds[0].mass` give? (Chapter 5, Many things.)
2. A program writes a file with `os.Create`. Why do we ask `file.Close()` for an error at the end? (Chapter 7, Files and tables.)
3. What does `readPenguins` give back, and why are two of the 344 rows left out? (Chapter 7, Files and tables.)
4. A line is fitted through points. What does its slope tell? (Volume F4, Chapter 14.)
:::

## The map of the chapter

@fig:f6-10-chapter-map shows the seven stops. The last one goes from a picture back to numbers.

::: figure fig:f6-10-chapter-map {fig=f6-10-chapter-map width=1 alt="A path with seven numbered stops. One, a ruler with a dot between its ends. Two, a dish with three brown colonies, the largest to the lower right. Three, a bean plant beside an axis. Four, a cloud of dots. Five, a circle, a square and a triangle. Six, a short and a long bar. Seven, a leaf laid over a grid."}
Seven stops. A value finds its place in @sec:from-number-to-place-on-paper, and words make marks in @sec:a-picture-made-of-words. Axes come in @sec:axes-by-program and all penguins in @sec:all-points-of-the-penguins. @sec:colours-for-every-reader and @sec:the-same-data-badly-and-well are about an honest picture, and @sec:a-photograph-is-a-grid-of-numbers holds the lab.
:::

## Predict

Write your answers on paper before you read on, and keep the paper.

1. You draw the height of a bean plant on four days, and the program puts each point at the right number of steps along the axis. You open the picture. What could still be wrong with it?
2. You put blue dye into water, and then twice as much dye into the same amount of water. You take a photograph of both cups. Does the red value of the picture fall to one half?

@sec:axes-by-program answers the first question. @sec:a-photograph-is-a-grid-of-numbers answers the second.
