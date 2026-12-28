---
title: Parents and their young
---

Go back to Hopkins and his 163 ears of maize. He could not see a single allele, and he had no way to count copies. He had a list of numbers, the oil in each ear, and he chose 24 ears from the top of the list. What a breeder can measure is the trait of the parents and the trait of the young. This section turns each of the two into one number.

## How strongly did you select?

Take ten bean plants, an example with made-up numbers. The mean pod length of each plant, in centimetres, is
$$ 7,\ 8,\ 9,\ 9,\ 10,\ 10,\ 11,\ 11,\ 12,\ 13. $$
The ten numbers add to 100, so the mean is 10. We write $z$ for the value of the trait in one individual, and $\bar{z}$ for its mean over all. You keep seed from the two best plants only, with 12 and 13. The mean of the chosen parents is 12.5. The gap between 12.5 and 10 says how strongly you selected.

::: definition def:e1-06-selection-differential (Selection differential) {lean="none: a name for a difference of two means, used in prop:e1-06-breeders-equation"}
The **selection differential** $S$ is the mean of the trait among the individuals that become parents, minus the mean of the trait among all individuals before selection. It has the unit of the trait.
:::

Here $S = 12.5 - 10 = 2.5$, in centimetres. If you kept the best four plants, with 11, 11, 12 and 13, their mean would be 11.75 and $S$ only 1.75. A smaller share of parents gives a larger $S$. When all individuals become parents, $S$ is 0.

In nature nobody chooses, but the number means the same. Take the mean before a dry season and the mean of the birds that live to breed. If some parents leave more young than others, count each parent once for each of its young.

## Do the young follow their parents?

Will the pods of the next crop have the mean 12.5? Think of why a plant had long pods. Part of the reason is its alleles. Another part is [[environmental-variation]]: a sunny corner, a root that met more water. The alleles go into the seed. The sunny corner does not. When you pick the longest pods, you pick good alleles *and* good luck, and only the first of these reaches the young.

How much of the gap reaches the young is a question for measurement. Take many families. For each one, mark a point: the mean of the two parents on the horizontal axis, and the value of the young on the vertical axis. Then draw the straight line that lies closest to all points. Its *slope* says how much the young change, on average, when the mean of the parents changes by one.

- Slope 1: parents who are 2 cm above the mean have young 2 cm above the mean. The young follow the parents fully.
- Slope 0: the line is level. The young have the same mean, whatever their parents were.
- Slope 0.4: parents who are 2 cm above the mean have young 0.8 cm above it.

This slope is the [[heritability>]] of the trait. Volume G1, Chapter 15, met heritability as the part of the variation of a trait that comes from the genes, and Volume G10 shows how the two ways to say it hang together. More exactly, the slope counts the part of the variation that parents pass on to young. The usual sign is $h^2$, read "h squared". Treat it as one sign for one number between 0 and 1.

Why the slope and not the height of the line? Because the slope compares families with one another. If the whole crop had a wet year, all young are taller, the line moves up, and the slope stays.

## A herd made by a program

Real records of parents and young carry many small complications, so look first at a herd that a program made. The simulation `breeder` gives each animal a value made of two parts, one from its genes and one from its surroundings. The heritability is set to 0.5. The next section describes the program. @fig:e1-06-parents-and-young shows the animals and their families.

::: figure fig:e1-06-parents-and-young {fig=e1-06-parents-and-young width=1 alt="Two graphs of simulated animals. Graph a: a histogram of the value of 500 animals, a hill around 0 from about minus 3 to 3. The 100 animals with the largest values, at the right end, are shaded as parents. Two upright lines mark the mean of all, 0, and the mean of the parents, 1.36; an arrow between them is labelled S. Graph b: a cloud of 300 points, the value of the young against the mean of its two parents, with a rising line of slope 0.54."}
Simulated data from the program `breeder`. The unit is the standard deviation of the trait. (a) Of 500 animals, the best 100 become parents. The gap between the two means is $S = 1.36$. (b) In 300 families that nobody selected, the line through the cloud has the slope 0.54. The heritability in the program is 0.5.
:::

The unit in the figure is the *standard deviation*, a usual size of the distance between an individual and the mean. A value of 2 is far above the mean, and few animals reach it.

Look at the cloud in the right graph. The young of one kind of parents differ widely, because each gets a new shuffle of alleles and new surroundings. The line still rises. Its slope came out as 0.54 with a standard error of 0.08, so 300 families are enough to tell 0.5 from 0 but not from 0.6.

## What heritability does not say

Francis Galton measured parents and their children in the 1880s and saw such a line with a slope below 1. The children of tall parents were taller than the mean, but less so than their parents [@galton1889]. Such a number is easy to read wrongly.

First, heritability belongs to a *population in its conditions*, not to one individual. Second, it can change. Grow the beans on an even field, and the part from the surroundings shrinks, so the slope rises, with the same alleles. Third, a heritability inside each of two groups says nothing about the cause of a difference *between* the groups. One group may have had better soil.

There is also a trap in the measurement. Parents and young often share more than alleles. Birds with a rich territory grow large, and so do their chicks, because of the food. The points then rise together, and the slope is too high. A careful study moves eggs between nests, or compares relatives who grew up apart.

::: check chk:e1-06-find-s
Eight cows give 18, 20, 22, 24, 24, 26, 28 and 30 litres of milk a day. A farmer breeds only from the best two. Find $\bar{z}$ and $S$.
:::

::: check chk:e1-06-slope-from-points
Three groups of families have parents with the mean values 8, 10 and 12, and young with the mean values 9.4, 10 and 10.6. What is the slope of the line, and what does it tell a breeder?
:::
