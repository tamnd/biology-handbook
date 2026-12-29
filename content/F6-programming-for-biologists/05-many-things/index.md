---
title: Many things
---

::: figure fig:f6-05-opening-plate {fig=f6-05-opening-plate width=1 alt="Open grassy land with a few thin aspens behind it. Four squares of string lie side by side on the ground, with low plants of several shapes in them. A sheet on a board has the columns area and species, with the rows 1, 4.375, then 2, 5.817, then 4, 7.600 and 240, 27."}
Squares of string on the open ground between aspens. On the sheet stand four rows of a table of 1922: the area in square metres, and the mean number of plant species that grew on it.
:::

A plant ecologist kneels in the open land between the aspens of northern Michigan. In front of them lies a square, one metre by one metre. They write down each kind of plant that grows in it. Then they begin again at the next square, 240 times.

The ecologist is Henry Allan Gleason, and @fig:f6-05-opening-plate shows such squares. A paper of 1922 has the result [@gleason1922]. One square held 4.375 species on average, and all 240 squares together held 27. So the same names came up again and again: 240 times 4.375 is 1,050 entries in the notes, for 27 kinds of plant.

How do you keep so many things? The programs of the last chapters gave each value a box with a name of its own. For 1,050 entries you would need 1,050 names, and the program would be longer than the notes.

You need ways to put many values under one name. There are three in this chapter: a row of boxes, a card with names and counts, and a box with parts for one animal. With them your program can hold a morning of birds, a table of penguins, and at last the squares of Gleason. Then it answers a question that nobody can answer by counting. If 240 square metres have 27 kinds of plant, how many kinds grow on the whole \qty{25}{km^2} of that land? The program will answer at once. Will you believe it?

## Goals

After this chapter you can:

- keep a list of values in a slice, add to it, walk along it, and say which numbers its boxes have;
- predict when two names share one row of boxes, and make a copy when you need one;
- count kinds with a map, and tell "not found" from "never looked for";
- describe one animal with a struct, and a table of animals with a slice of structs;
- fit a line through logarithms, and say where it stops being a guide.

## Are you ready?

The answers are at the start of the solutions.

::: check chk:f6-05-ready
1. A text has 6 letters. Which number does its last letter have in Go? (Chapter 3, Choices and loops.)
2. A function gets the number 5 in its box `n` and changes `n` to 6. The caller gave it the variable `count`, which holds 5. What does `count` hold afterwards? (Chapter 4, Functions.)
3. What does it mean that a function returns an error that is not `nil`? (Chapter 4, Functions.)
4. What does the line of least squares through a cloud of points make as small as it can? (Volume F4, Chapter 14.)
:::

## The map of the chapter

@fig:f6-05-chapter-map shows the six stops, from one row of boxes to the squares of string.

::: figure fig:f6-05-chapter-map {fig=f6-05-chapter-map width=1 alt="A winding path with six numbered stops. One, a sparrow on a row of three boxes. Two, two small boxes that point to the same row. Three, a card of counts. Four, a penguin beside a box with three parts. Five, three such boxes in a column. Six, three nested squares with plants."}
Stop 1 is @sec:a-list-of-species-in-a-slice, stop 2 is @sec:two-slices-one-row-of-boxes, and so on to @sec:species-and-area-by-program. The first three keep many values of one kind, the next two many facts about many animals, and the last one uses all of them outdoors.
:::

## Predict

Write your answers down.

1. You have a list of masses under the name `raw`. You write `clean := raw` and then repair one wrong mass in `clean`. What does `raw` hold now?
2. A tally of birds holds four tree sparrows and two spotted doves. You ask the program for the count of the great egret, a bird that nobody has typed in. Does it stop with a message, or does it give a number?
3. Guess the number of kinds of plant on the \qty{25}{km^2} of the aspen land.

The answers are in @sec:two-slices-one-row-of-boxes, @sec:a-map-from-name-to-count and @sec:species-and-area-by-program.
