---
title: A rival with another mechanism
---

Look once more at the ten groups, and this time subtract. By how much did each group grow from birth to division?

| Group | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Birth (µm) | 1.68 | 1.82 | 1.89 | 1.96 | 2.02 | 2.08 | 2.15 | 2.23 | 2.36 | 2.92 |
| Division (µm) | 4.23 | 4.29 | 4.36 | 4.41 | 4.44 | 4.49 | 4.59 | 4.61 | 4.78 | 5.28 |
| Added (µm) | 2.55 | 2.47 | 2.47 | 2.45 | 2.42 | 2.41 | 2.44 | 2.38 | 2.42 | 2.36 |

From the first group to the last the length at birth rises by 74 percent. The length added falls by 7 percent. A cell adds nearly the same length, whether it was born short or long.

::: model mod:f5-15-adder (The adder) {lean="none: a set of assumptions about cells, with no statement to prove"}
*Assumptions.* Each cell adds the same length $\Delta$ between birth and division, whatever its length at birth. The followed daughter gets the share $f$ of the length. What differs from cell to cell is chance.

*The rule.*
$$ L_d = L_b + \Delta. $$ {#eq:f5-15-adder}

*Where it fails.* It does not say how a cell could know what it has added.
:::

## A mechanism that needs no memory

How can a cell know how long it was at birth? It need not. Let the cell make one protein, and let the amount made go in step with the length that is added. The protein gathers at the middle. When the stock there is large enough, the cell divides, and the stock is used up. The next cell starts from an empty store. The length added is then the length that fills the store, and that is the same for short cells and long ones.

This is a difference in mechanism and not in the shape of a curve. The timer has a clock, the sizer has a ruler, and the adder has a store that is emptied at each division. Rules of this kind belong to [[cell-size-control>]], and Volume C5 has more on them.

A rival is worth most when it is as cheap as the model that it attacks. The adder has one parameter, as the timer and the sizer have. Its best $\Delta$ is the difference of the means, $4.548 - 2.111 = 2.437$ µm. So it gives the same means, and it could not fail there. Now the tests that could fail.

**Residuals.** For the ten groups they run from $+0.12$ to $-0.08$ µm. That is an eighth of the range of the timer. The typical miss is 0.63 µm. A free straight line, with one parameter more, does no better: 0.63 as well.

**One percent.** Does the adder hold a steady length? The next derivation answers this.

::: derivation der:f5-15-steady-length (Why the adder holds its length) {lean="none: two lines of algebra that the text does in full"}
A cell with the length $L_b$ at birth divides at $L_b + \Delta$. The next cell gets the share $f$:
$$ L_b(n+1) = f\,\bigl(L_b(n) + \Delta\bigr). $$
Here $n$ counts the generations. At the fixed point $L^*$ the length comes back unchanged:
$$ L^* = f L^* + f \Delta, \qquad (1 - f) L^* = f \Delta, \qquad L^* = \frac{f \Delta}{1 - f}. $$
Take the line of the fixed point, $L^* = f(L^* + \Delta)$, away from the rule:
$$ L_b(n+1) - L^* = f\,\bigl(L_b(n) - L^*\bigr). $$
In words: each division multiplies the gap to the normal length by $f$. The share $f$ lies between 0 and 1, so the gap shrinks in each generation, from any start.
:::

::: example ex:f5-15-steady-length (Length at rest, and one percent)
With $f = 0.464$ and $\Delta = 2.437\ \text{µm}$ the length at birth settles at
$$ \frac{0.464 \times 2.437\ \text{µm}}{1 - 0.464} = 2.11\ \text{µm}. $$
Raise $\Delta$ by one percent and the length rises by one percent. Raise $f$ by one percent, to $0.4686$, and
$$ \frac{0.4686 \times 2.437\ \text{µm}}{1 - 0.4686} = 2.149\ \text{µm}, $$
a rise of 1.9 percent. As a check with easy numbers, take $f = 1/2$. Then $L^* = \Delta$: a cell is born with the length that it will add.
:::

So the store does two things at once. It gives the flat residuals, and it brings the lineage back after an accident. In the terms of Chapter 2, Discrete steps, the slope of the rule at its [[fixed-point]] is $f$, about one half. The timer has the slope 1 there and pushes nothing back. The sizer has the slope 0 and is back at once.

## A forecast for cells that start wrong

Three slopes, so three forecasts. Nobody has used them in a fit yet. Look for all cells at 37 °C that were born more than 1.3 times as long as the mean and could be followed for five more generations. There are 472. They were 3.33 µm long at birth on average.

| Generation | Timer (µm) | Sizer (µm) | Adder (µm) | Measured (µm) |
| --- | --- | --- | --- | --- |
| 0 | 3.33 | 3.33 | 3.33 | 3.33 |
| 1 | 3.33 | 2.11 | 2.68 | 2.73 |
| 2 | 3.33 | 2.11 | 2.37 | 2.40 |
| 3 | 3.33 | 2.11 | 2.23 | 2.24 |
| 4 | 3.33 | 2.11 | 2.17 | 2.19 |

For the adder, add 2.437 and multiply by 0.464, line after line: $0.464 \times (3.33 + 2.437) = 2.68$. The measured cells come back a little more slowly, but close to this path. Cells that were born short come back from below in the same way (@fig:f5-15-way-back).

::: figure fig:f5-15-way-back {fig=f5-15-way-back width=1 alt="Panel a: residuals of the adder against length at birth: ten large dots lie close to the zero line in a cloud of small dots. Panel b: length at birth against generation from 0 to 5. Dots for long cells fall from 3.3 to 2.2 and dots for short cells climb from 1.7 to 2.1 micrometres. The solid line of the adder follows them, the dashed line of the timer stays level, the dotted line of the sizer jumps to 2.1 at once."}
The adder at 37 °C. (a) Its residuals, drawn as in @fig:f5-15-timer-and-sizer. (b) The way back of cells born too long (472) and too short (1,258). Dots are means of the measured cells, lines are the three rules, with nothing fitted again. Data from [@tanouchi2017].
:::

Other groups had found the same rule in their own cells. In 2014 Manuel Campos and co-workers reported it for *E. coli* and for a second kind of bacterium [@campos2014]. Sattar Taheri-Araghi and co-workers did so soon after, and the names timer, sizer and adder are in their paper [@taheriaraghi2015]. The idea is older. In 1997 W. J. Voorn and L. J. H. Koppes weighed several rules and kept the rule of a fixed added size, because it was the one that they could not reject [@voorn1997].

## Now criticise the winner

Do not stop at the model that you like. At 37 °C the residuals of the adder still lean a little: long cells add 7 percent less. The slope is 0.93 or less there, and 1.09 at 25 °C, where the adder needs 1. The typical miss of 0.63 µm is a quarter of $\Delta$, so for a single cell it is a poor forecast. The adder is a good rule for the mean of many cells, with a small error of its own that somebody has to explain.

::: pitfall pit:f5-15-wrong-axis (Sorted by the outcome)
Sort the same cells by their length at *division* and look at the added length again. Now it climbs from 1.91 µm in the first group to 3.47 in the last, and the adder seems refuted. But a cell that by chance adds much is long at division, so it lands in the last group for that reason. Sorting by an outcome makes a slope out of chance. Sort by what was fixed before the chance came in, here the length at birth. Kar and co-workers show how such plots have misled people about the growth of cells [@kar2021].
:::

::: lab lab:f5-15-three-rules (Three rules at another temperature) {kind=data data=dividing-rods minutes=40}
*Question.* The three rules were judged at 37 °C. Which one stands at 25 °C?

*Your prediction.* Write down now what the residuals of each rule will do from the first group to the last.

*Work.* You need paper and a pocket calculator. The table has 4,485 cells at 25 °C in ten groups, from the file `ten-groups.csv` of the data set.

| Group | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Birth (µm) | 1.46 | 1.61 | 1.70 | 1.78 | 1.87 | 1.97 | 2.09 | 2.27 | 2.58 | 3.40 |
| Division (µm) | 3.82 | 4.01 | 4.17 | 4.10 | 4.25 | 4.42 | 4.54 | 4.75 | 5.04 | 5.95 |

1. Take the mean of each line. Find $c$, $S$ and $\Delta$ from the two means.
2. Work out the residuals of the ten groups for each rule.
3. Draw three residual plots on one scale, from $-1.5$ to $+1.5$ µm.
4. Say which rule you reject and why. Then look at the plot of the winner on a scale ten times larger.

*What could be wrong.* A mean of ten groups hides the scatter of the single cells. The groups were cut by the length at birth, and an error in that length pushes a cell into the wrong group. Threads are still in the table, most of them in group 10.

*Next.* The slope of the winner has the opposite sign at 25 °C and at 37 °C. Think of one cause in the cells and one in the measurement, and say what would tell them apart.
:::

::: check chk:f5-15-way-back-of-short
Cells born below 0.85 times the mean were 1.70 µm long at birth on average. What does the adder foretell for their daughters and for the daughters of those? The measured means are 1.96 and 2.03 µm.
:::

::: check chk:f5-15-is-it-a-rival
Somebody offers a rival to the adder: "$L_d$ is a parabola in $L_b$ with three free numbers." It misses by a little less on the seen cells. Why is this a weak rival?
:::
