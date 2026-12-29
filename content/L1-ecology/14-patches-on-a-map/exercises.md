---
title: Exercises
---

One star means a short problem, and three stars mean a small project. When a problem speaks of an edge, ask first how far the effect reaches. When it speaks of a count of species, ask for the list.

::: exercise exr:l1-14-loss-or-breaking {level=1 kind=context}
Say for each case whether it is mostly loss of habitat, mostly breaking up, or both.

1. A power line needs a clearing 30 m wide and 40 km long through a forest of 3,000 square kilometres.
2. A marsh of 200 hectares is drained from one side, and 80 hectares in one piece are left.
3. Half of a forest becomes fields, and the other half is left as sixty small woods.
4. A dam floods a valley, and the hilltops become islands.
:::

::: exercise exr:l1-14-edge-per-hectare {level=1 kind=computation}
Four square woods have 1, 4, 16 and 100 hectares.

1. Give the side of each and the length of its whole edge in metres.
2. How many metres of edge has each wood for one hectare?
3. By what factor does the edge for one hectare fall when the area grows by a factor of 4?
:::

::: exercise exr:l1-14-park-core {level=1 kind=computation}
A square park of 25 hectares lies in a city. The noise of the streets reaches 50 m into it.

1. Which share of the park is free of the noise, and how many hectares is this?
2. A path that cars may use cuts the park into two equal halves. What is the share now? Leave out the area of the path.
:::

::: exercise exr:l1-14-ten-dots {level=1 kind=data}
These are the times, in years, after which half of the species of undergrowth birds were gone [@ferraz2003].

| Size of the piece | Half times |
| --- | --- |
| About 1 to 3 hectares, mean 1.8 | 5.0, 5.0, 4.6, 4.2, 6.3 |
| About 11 to 13 hectares, mean 11.5 | 5.8, 10.4, 5.7, 9.0 |

1. Work out the mean of each group.
2. By which factor is the area larger, and by which factor the time?
3. Do the two groups overlap? What does this say about a single piece of 11 hectares?
:::

::: exercise exr:l1-14-two-lists {level=1 kind=data}
In an example with made-up lists, a small island is searched twice. In May it has the species A, B, C, D, E, F, G and H. In November it has A, B, C, D, I, J, K and L.

1. How many species are there each time? How many were lost, and how many came?
2. Species M came in June and was gone in September. Do the lists show it?
3. So does a study with two searches a year find too much turnover or too little?
:::

::: exercise exr:l1-14-salamander-year {level=1 kind=data}
Look at the salamanders in @fig:l1-14-frogs-2020. Their risk was 18.8, 11.1, 5.5 and 5.3 percent in the four springs.

1. What would you have concluded in the summer of 2020, with three springs in hand?
2. What does the spring of 2021 do to this conclusion?
3. Name one thing other than traffic that could make the risk fall from year to year.
:::

::: exercise exr:l1-14-thousand-for-ten {level=2 kind=computation}
The authors of the bird study read a rough rule from their graph: an area 1,000 times larger makes the half time 10 times longer [@ferraz2003].

1. Show that this means: an area 8 times larger makes the time 2 times longer.
2. A piece of 10 hectares has a half time of 8 years. What does the rule give for 80 hectares and for 10,000 hectares?
3. A reserve must keep half of its species for 100 years. Which area does the rule ask for, and how much do you trust the answer?
:::

::: exercise exr:l1-14-road-to-balance {level=2 kind=derivation}
Take the made-up island of @sec:islands-that-were-emptied. The coast has 100 species. In each month one tenth of the missing species arrive, and one tenth of those present die out.

1. Let $S$ be the number at the start of a month. Show that the number at the end is $10 + 0.8S$.
2. Show that the distance to 50, which is $50 - S$, becomes 0.8 times as large in each month.
3. The island starts empty. After how many months is it within 5 species of the balance?
4. What happens if it starts with 90 species, like a hilltop that was cut off by a new lake?
:::

::: exercise exr:l1-14-marked-beetles {level=2 kind=data}
In an example with made-up numbers, 240 marked beetles are set free in a middle clearing. Later 18 are found in the clearing that is joined to it by a lane, and 5, 7 and 6 in the three clearings without a lane.

1. How many times as many beetles reached the joined clearing as an average one of the others?
2. If the lane did nothing, how many of the 36 would you expect in the joined clearing?
3. Can this one block show that lanes work? What do you need?
4. The three clearings without a lane were smaller than the joined one with its lane. Which other explanation is now open?
:::

::: exercise exr:l1-14-there-and-back {level=2 kind=computation}
A frog must cross the road twice in a spring, to the pool and back. The risk for one crossing was 28.3 percent in 2019 and 8.8 percent in 2020 [@leclair2021]. Suppose that the two crossings are independent.

1. Which share of the frogs lives through both crossings, for each risk?
2. Suppose that a frog must do this for three springs in a row, always with the same risk. Which share is alive after that, if nothing else kills it?
3. Why does a difference in the risk of one crossing grow over a life?
:::

::: exercise exr:l1-14-lists-of-four {level=2 kind=computation}
An example with made-up lists: a large wood has the plants 1 to 8. Three small woods have the plants 1, 2, 3 and 9 (first wood), 1, 2, 4 and 10 (second), and 1, 3, 5 and 11 (third). The total area of the small woods equals that of the large one.

1. How many species has each, and how many have the three small woods together?
2. Plants 4, 6, 7 and 8 grow only in shade far from edges. How many of these do the small woods hold?
3. Which would you buy, and what did you have to decide before you could answer?
:::

::: exercise exr:l1-14-fifty-million {level=2 kind=estimation}
A world map found about 50 million pieces of tropical forest with a mean of 29 hectares, and about 50 million kilometres of edge in all [@brinck2017].

1. How large is the total area, in square kilometres?
2. How many kilometres of edge has a piece on average?
3. How long is the edge of a square of 29 hectares? Compare it with part 2.
4. What does the difference tell you about the sizes of most pieces?
:::

::: exercise exr:l1-14-best-rectangle {level=3 kind=derivation}
A patch is a rectangle with the sides $a$ and $b$, and an edge effect reaches the distance $d$ from each side, with $a \ge 2d$ and $b \ge 2d$.

1. Show that the core has the area $ab - 2d(a + b) + 4d^2$.
2. Show that $(a + b)^2 = (a - b)^2 + 4ab$.
3. Conclude that among all rectangles of the same area the square has the most core.
4. A river wood must be a strip 150 m wide. Which reach $d$ leaves it no core, whatever its length?
:::

::: exercise exr:l1-14-your-own-map {level=3 kind=estimation}
Work with a satellite picture or a printed map of a region that you know, at a table. Do not go out for this problem.

1. Choose a square of 10 km by 10 km that has woods in it. Say how you chose it, so that another person could do the same.
2. Lay a grid of 100 points over it. Count the points that fall on wood, and those that lie on wood within 100 m of its edge.
3. Estimate the share of wood, and the share of the wood that is within 100 m of an edge. Give a range for each.
4. Compare with the 19 percent of tropical forest within 100 m of an edge [@brinck2017]. Why can your number differ, apart from chance?
:::

::: exercise exr:l1-14-moss-on-a-stone {level=3 kind=context}
Moss on flat stones is a home for mites and other animals of less than a millimetre. You may cut the moss of sixteen stones in a garden into any shape, and later count the animals under a microscope with a specialist.

1. Plan an experiment that separates less moss from more pieces of moss. Say which groups you need and how many stones are in each.
2. Say how you give the stones to the groups, and what the control is.
3. Draw the result that you expect if only the amount matters.
4. Your experiment ends after six months. What can it say about a forest, and what not?
:::
