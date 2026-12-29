---
title: Rods that divide in a channel
---

Take the first cell of the first lineage at 37 °C. In the picture of its birth it is 2.10 µm long. It grows for 33 minutes, and in the last picture before it splits it is 4.73 µm long. The daughter at the closed end is 2.53 µm long at birth. Here are the first five lives, one after the other [@tanouchi2017].

| Cell | Length at birth (µm) | Length at division (µm) | Next birth (µm) |
| --- | --- | --- | --- |
| 1 | 2.10 | 4.73 | 2.53 |
| 2 | 2.53 | 4.66 | 2.09 |
| 3 | 2.09 | 4.21 | 1.98 |
| 4 | 1.98 | 4.75 | 2.38 |
| 5 | 2.38 | 4.34 | 2.23 |

The last number of a line is the first number of the line below. This is a rule with steps, as in Chapter 2, Discrete steps, and the step is one generation. @fig:f5-15-birth-to-birth shows it.

::: mechanism mech:f5-15-birth-to-birth (From one birth to the next)
1. A rod is born with the length $L_b$.
2. It grows along its axis. Its width stays nearly the same, so the length tells its size.
3. At the length $L_d$ it splits near the middle.
4. The daughter at the closed end gets the share $f$ of the length. It is the next cell of the lineage, and its length is the next $L_b$.

::: figure fig:f5-15-birth-to-birth {fig=f5-15-birth-to-birth width=1 alt="Four panels with the closed end of a channel at the bottom. Panel a: a short rod, its length marked as birth. Panel b: the rod is longer. Panel c: the rod is more than twice as long as at birth and has a pinch in the middle, its length marked as division. Panel d: two short rods, the lower one marked as the next birth."}
One generation in a channel with its closed end below. Drawings, with the lengths in proportion to the means at 37 °C. The upper daughter in (d) is lost from view later, and the lower one is followed.
:::
:::

## A clock in the cell

What tells a cell to divide? The plainest idea is a clock. Each cell runs for the same time and then divides. While it runs, it grows by the same percentage each minute. The same percentage for the same time gives the same factor. Call it $c$.

::: model mod:f5-15-timer (The timer) {lean="none: a set of assumptions about cells, with no statement to prove"}
*Assumptions.* Each cell runs for the same time from birth to division. Each cell grows by the same percentage per minute. The followed daughter gets the share $f$ of the length. What differs from cell to cell is chance, and it does not depend on the length at birth.

*The rule.*
$$ L_d = c\, L_b. $$ {#eq:f5-15-timer}

*Where it fails.* This is what the chapter has to find out.
:::

::: example ex:f5-15-fit-the-timer (One number, fitted)
For 11,040 cells at 37 °C the mean length is $2.111$ µm at birth and $4.548$ µm at division. So take
$$ c = \frac{4.548\ \text{µm}}{2.111\ \text{µm}} = 2.154. $$
With the means not rounded it is 2.155. The followed daughter gets the share $0.464$ on average, from the same data. The model then gives for the next birth
$$ 0.464 \times 2.154 \times 2.111\ \text{µm} = 2.11\ \text{µm}. $$
:::

That is the mean length at birth again, so the lineage neither grows nor shrinks. The other two temperatures work as well:

| Temperature | Cells | Mean birth (µm) | Mean division (µm) | $c$ | $f$ | Next birth in the model (µm) |
| --- | --- | --- | --- | --- | --- | --- |
| 37 °C | 11,040 | 2.11 | 4.55 | 2.155 | 0.464 | 2.11 |
| 27 °C | 3,726 | 1.70 | 3.70 | 2.170 | 0.461 | 1.71 |
| 25 °C | 4,485 | 2.07 | 4.51 | 2.173 | 0.460 | 2.07 |

The followed daughter gets a little less than half of the length. The pictures do not say why, and the model takes the share as it is. The factor hardly moves between 25 and 37 °C, though the time from birth to division falls from 68 to 33 minutes. At each temperature one fitted factor gives the means to within 0.01 µm. It is tempting to stop here.

## An agreement that could not fail

Look again at what was tested. The number $c$ was made from the two means, so it gives the second mean from the first. That is arithmetic. And the next birth? In these lineages the mean length does not drift over 70 generations. Whatever a cell does inside, the mean factor of growth and the mean share must then undo each other: $c f = 1$, or nearly so. A cell with a clock obeys this, and so does a cell with a ruler, and so does a cell that throws dice.

A test that each rival passes tells you nothing about the rivals. So ask of each agreement: could it have come out otherwise? If the answer is no, it does not count.

In Chapter 14, Fitting, [[model-fitting]] looks for the parameters with which a given model comes nearest to the data. Fitting takes the form of the model for granted. Now the form itself is on trial.

::: definition def:f5-15-model-criticism (Model criticism) {lean="none: a name for a way of working, with no statement to prove"}
**Model criticism** is the search for places where a fitted model and the world disagree. It looks at the pattern of the misses, at data that the fit has not used, at the numbers and assumptions on which the results lean, and at rival models.
:::

The statistician George Box wrote that learning in science goes round a loop of criticism and estimation [@box1980]. Estimation is the fit. Criticism sends you back to change the model, and then you fit again.

Criticism does not ask whether a model is true. The timer leaves out thousands of molecules, and nobody blames it for that. It asks where the model goes wrong, by how much, and whether that matters for your question.

::: check chk:f5-15-could-it-fail
A model of a pond has one parameter, the growth rate of the duckweed. A student sets the growth rate so that the model gives the area seen on day 10. Then the student reports: "The model gives the right area on day 10." Is that a test? Name one that is.
:::

::: check chk:f5-15-timer-by-hand
Use @eq:f5-15-timer with $c = 2.155$ on cells 2 and 5 of the first table. What length at division does the model give, and by how much does it miss?
:::
