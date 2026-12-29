---
title: Phase lines and planes
---

::: figure fig:f5-05-opening-plate {fig=f5-05-opening-plate width=1 alt="On the left a drawing of two rows of seven round wells, for days 0 to 6. In the upper row the wells grow paler, and in the lower row they grow darker. On the right a graph with one line for each row, on a logarithmic axis from 100 to 100,000 cells in one microlitre. One line falls from 300 to 122. The other climbs from 600 to 15,236. A dashed level at 430 lies between the two starts."}
Two cultures of yeast on sugar, as a drawing, and our calculation of their densities with the growth rates of the paper [@sanchezgore2013]. The axis on the right is logarithmic. One culture starts below the dashed level and one above it.
:::

Somebody puts a little baker's yeast into two wells of a plastic plate. Both wells hold the same warm sugar water. Once a day a small drop from each well goes into fresh sugar water, and the rest is thrown away. Only the first number differs: one starts with 300 cells in each microlitre, the other with 600.

After six days the second well is cloudy, with more than 15,000 cells in a microlitre. The first is almost clear. Its yeast is dying out, day by day, in the middle of food. @fig:f5-05-opening-plate shows our calculation. In the laboratory such cultures did the same: they collapsed or they settled at a high number, and the start decided which [@sanchezgore2013].

Somewhere between 300 and 600 there must be a line that nobody has drawn on the plate. How could you find it? You could run the calculation again from a hundred starts. But there is a shorter way, and it is the question of this chapter: how can you see where a system goes without solving its equations?

The way is a picture with arrows: a line for one number, and a map for two.

## Goals

After this chapter you can:

- turn an equation for one changing number into a line with arrows, and read from it where each start ends;
- tell from a slope whether a resting point pulls or pushes, and how fast;
- explain why some populations have a critical size, and say what evidence shows it;
- draw arrows and nullclines for two numbers, step by step;
- test with four slopes whether a resting point in the plane is stable;
- read a phase plane that was measured, and name what it leaves out.

## Are you ready?

If an answer does not come, read the place named after the question again.

::: check chk:f5-05-ready
1. A pond has 200 snails, and each snail adds 0.5 snails a month. How many snails a month is that? (Volume F1, the chapter Growth.)
2. What is a fixed point of a rule with steps, and when does it pull? (Chapter 2, Discrete steps.)
3. What does $\frac{dN}{dt} = -3$ say in words, if $N$ counts birds and $t$ counts days? (Chapter 3, Rates of change.)
4. A quantity follows $\frac{dx}{dt} = -0.5\,x$. How does its graph look? (Chapter 3, Rates of change.)
5. In the logistic equation, what does the factor $1 - N/K$ do when $N$ is close to $K$? (Chapter 4, Limits to growth.)
:::

## The map of the chapter

@fig:f5-05-chapter-map shows the path. The first three stops need one number, and the next four need two.

::: figure fig:f5-05-chapter-map {fig=f5-05-chapter-map width=0.9 alt="A path with nine stops in two rows, each with a small icon: a line with two arrows that meet, a tangent on a falling curve, an open circle between two arrows, a point with one arrow in a plane, two crossing lines, a spiral, two kinds of yeast cells, three circles of growing size, and a warning triangle."}
Nine stops, in the order you meet them: @sec:a-phase-line-for-a-pond, @sec:the-slope-where-change-stops, @sec:a-critical-size-for-yeast-and-moths, @sec:two-numbers-make-a-phase-plane, @sec:nullclines-step-by-step, @sec:stability-in-the-phase-plane, @sec:makers-and-takers-in-the-phase-plane, @sec:phase-lines-across-scales and @sec:phase-lines-wrong-ideas.
:::

## Predict

Write your answers on paper and keep it.

1. A colony of birds has room for 400 pairs. It grows above 50 pairs and shrinks below. Draw the number of pairs against time for starts of 48, 52 and 450.
2. A flower has one kind of bee, and the bee has one kind of flower. Can a start with few plants work, if there are many bees?

@sec:a-critical-size-for-yeast-and-moths answers the first, and @sec:nullclines-step-by-step the second.
