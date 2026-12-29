---
title: Reading R
---

::: figure fig:f6-15-opening-plate {fig=f6-15-opening-plate width=1 alt="On the left a cloth bag hangs from a spring scale, and a dashed outline shows the penguin in it. On the right a gentoo penguin stands beside an upright ruler, and two dashed lines mark the two ends of its flipper. Between the two pictures stands a large tilde. Under them the same three things stand as a formula of R: mass, tilde, flipper."}
Two measurements of one bird, and the small sign that joins them in the language R. Drawing made for this chapter, not to scale. The bird, the bag and the ruler follow the methods of the study [@gorman2014].
:::

You have weighed penguins in this volume with a program of your own. The people who caught those birds did their sums too, and their paper says with what: all the statistics were done in the language R [@gorman2014].

They are not the only ones. A survey of more than 60,000 papers from 30 journals of ecology looked for the main tool of each analysis. In 2008 it was R in 11.4 percent of them, and in 2017 in 58.0 percent [@lai2019].

So one day you will open the script behind a paper about birds, trees or frogs, because you want to know what was done. Many lines will look familiar. Then comes one like this:

`three <- lm(mass ~ flipper * species, data = birds)`

It holds no loop and no formula that a mathematics book would print. A small wave stands where you expect an equals sign, and a star stands between a length and a name, which nobody can multiply. Yet this line holds the whole idea of a study. What does it say about penguins?

## Goals

After this chapter you can:

- read a short R script aloud, line by line, in plain words;
- say what an arrow, a pipe and a tilde do, and find the place in a script where missing values are treated;
- turn a model formula into a sentence of biology, and turn such a sentence into a formula;
- read a table of coefficients in which most rows are differences from a base group;
- say from the code of a plot what the picture will show;
- check an analysis in one language with the same analysis in another.

## Are you ready?

These four questions look back at earlier chapters and at Volume F4. The answers are at the start of the solutions.

::: check chk:f6-15-ready
1. In Go, `masses` is a slice with three values. What are the numbers of its places? (Chapter 5, Many things.)
2. A table has NA in place of a mass. Why is it wrong to read it as 0? (Chapter 7, Files and tables.)
3. The function `fitLine` gives back a slope and a start. What does the slope say, and what is its unit when the masses are in g and the lengths in mm? (Chapter 5.)
4. A [[regression-line]] is chosen so that certain squares have the smallest sum. Which squares? (Volume F4, Chapter 14.)
:::

## The map of the chapter

@fig:f6-15-chapter-map shows six stops. The first two teach enough R to follow a table through a script. The next two are about the tilde, and the last two about plots and about other languages.

::: figure fig:f6-15-chapter-map {fig=f6-15-chapter-map width=1 alt="A path with six numbered stops and a small picture at each. One, vectors, three boxes in a row. Two, a pipe, three small tables of falling height with arrows between them. Three, the tilde, large. Four, one line or three, three lines of different colours. Five, layers, three sheets one over another. Six, three languages, three pages with the words Go, Py and R."}
Six stops, one for each section from @sec:a-language-made-for-tables to @sec:one-analysis-three-languages.
:::

## Predict

Write your answers on paper before you read on.

1. A vector in R holds four body masses, and one of them is NA. What does `mean` give: the mean of the other three, a mean with a zero in it, or something else?
2. A line through all 342 penguins says that a bird with a flipper longer by 1 mm is heavier by 49.7 g, on the mean. You draw a line of its own for each of the three species. Will the three slopes lie around 49.7, will all be larger, or will most be smaller?

@sec:a-language-made-for-tables answers the first question, and @sec:one-slope-or-three answers the second.
