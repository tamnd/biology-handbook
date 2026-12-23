---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For every estimate, give a low and a high, take the geometric mean for your single number, and ask of the result: which rung of the ladder does this put the answer on?

::: exercise exr:f1-03-what-is-it {level=1 kind=context}
In two or three sentences, say what a Fermi estimate is and why it aims to fix the order of magnitude of a quantity and not its exact digits. Use the words "factors" and "geometric mean".
:::

::: exercise exr:f1-03-geometric-means {level=1 kind=computation}
For each pair, work out the ordinary average and the geometric mean, and say by what factor the geometric mean lies from each end.

1. A low of 4 and a high of 9.
2. A low of 10 and a high of 1000.
3. A low of 2 and a high of 200.
:::

::: exercise exr:f1-03-split-heartbeats {level=1 kind=context}
You want the number of times a human heart beats in a lifetime. Write a split into factors you could each guess, and check that their units chain to "beats per life".
:::

::: exercise exr:f1-03-piano-smaller {level=2 kind=estimation}
Redo the piano-tuner estimate of @est:f1-03-piano-tuners for a town of 300000 people, keeping every other factor the same.

1. How many tuners does the estimate give?
2. By what factor does the answer change from the Chicago figure, and why is that no surprise?
3. Does the town still support a full-time tuner? Say what your estimate implies.
:::

::: exercise exr:f1-03-heartbeats {level=2 kind=estimation}
Estimate the number of heartbeats in a human lifetime, using the split from @exr:f1-03-split-heartbeats.

1. Give each factor a low and a high, and take the geometric mean of each.
2. Multiply for the best estimate, and give the answer to one significant figure.
3. Carry the lows and the highs through for an honest range.
:::

::: exercise exr:f1-03-hairs {level=2 kind=estimation}
Estimate the number of hairs on a human head by area: the area of the scalp divided by the area of skin each hair sits on.

1. Give a low and a high for the scalp area and for the number of hairs in a square centimetre, and take the geometric mean of each.
2. Multiply for the number of hairs, to one significant figure.
3. Name the factor you are least sure of, and say how you could tighten its bracket.
:::

::: exercise exr:f1-03-carry-range {level=2 kind=computation}
An estimate has three factors. Their lows are 5, 20 and 2; their highs are 20, 80 and 8.

1. Take the geometric mean of each factor and multiply for the best estimate.
2. Multiply the three lows, and the three highs, for the range.
3. The best estimate should be the geometric mean of the low product and the high product. Check that it is.
:::

::: exercise exr:f1-03-leaves-by-mass {level=2 kind=estimation}
Estimate the leaves on the tree of @sec:the-leaves-on-a-tree a third way, by mass: the total mass of the tree's leaves divided by the mass of one leaf.

1. Give a low and a high for the fresh mass of all the leaves, and for the mass of one leaf, and take the geometric means.
2. Work out the number of leaves.
3. Does your answer agree, within a factor of a few, with the $10^{5}$ of the branch count and the $6 \times 10^{4}$ of the area count? Say what the agreement of three routes tells you.
:::

::: exercise exr:f1-03-score {level=2 kind=context}
A student estimates $8 \times 10^{4}$ beans in a jar, then counts $3 \times 10^{4}$.

1. Work out the score ratio, estimate divided by count.
2. Is this a good Fermi estimate by the rule of @sec:the-leaves-on-a-tree? Say why.
3. The student guessed the beans per scoop well but the scoops per jar badly. Which kind of error does a score ratio above one point to here, and why?
:::

::: exercise exr:f1-03-red-cells {level=2 kind=estimation}
Estimate the number of red blood cells in a single drop of blood, by factors, then compare with the figure from Chapter 2 that a millilitre of blood holds about $5 \times 10^{9}$ red cells.

1. Split the count into "cells per millilitre" and "millilitres in a drop", give a low and a high for the drop's volume, and estimate.
2. Does your estimate agree with the Chapter 2 figure to within a factor of a few?
:::

::: exercise exr:f1-03-why-geometric {level=2 kind=derivation}
The geometric mean $g$ of a low $a$ and a high $b$ is defined by the condition that it lies the same factor above the low as below the high.

1. Write that condition as an equation in $a$, $b$ and $g$, and solve it to show $g = \sqrt{a \times b}$.
2. Take the logarithm of $g = \sqrt{a \times b}$ and show that $\log g$ is the ordinary average of $\log a$ and $\log b$, so $g$ is the midpoint on a logarithmic scale.
:::

::: exercise exr:f1-03-two-directions {level=2 kind=context}
You estimate a quantity two ways and get $4 \times 10^{7}$ and $9 \times 10^{7}$ by one pair of routes, and $4 \times 10^{7}$ and $2 \times 10^{10}$ by another pair.

1. Which pair agrees in the sense of @sec:check-from-a-second-direction, and which does not?
2. For the pair that disagrees, say what you would do next and why the disagreement is itself useful.
:::

::: exercise exr:f1-03-jar-lab {level=3 kind=estimation}
Do @lab:f1-03-grains-in-a-jar with real rice or beans.

1. Report your armchair guess, your factor estimate, and your count, each with its range.
2. Work out the score ratio of estimate to count, and say whether the estimate landed within a factor of three.
3. Name the factor you guessed worst, and say by how much, and how you would guess it better next time.
:::

::: exercise exr:f1-03-breaths {level=3 kind=estimation}
Estimate the number of breaths a person takes in a lifetime, then use it to estimate the total volume of air breathed in a life, in cubic metres.

1. Split each quantity into factors, guess each as a low and a high, and take the geometric means.
2. Give both answers to one significant figure, with a range.
3. Check the volume of air a second way, from a rough daily figure, and say whether the two agree.
:::
