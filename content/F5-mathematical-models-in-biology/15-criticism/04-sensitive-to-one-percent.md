---
title: Sensitive to one percent
---

Give a cell a clock that runs a little too long, so that its length is multiplied by 2.176 and not by 2.155. That is one percent more. In one generation nobody could see it: 0.02 µm at birth. Now let the lineage run. The next cell starts one percent longer, grows by the same factor, and gains one percent again.

$$ 1.01, \quad 1.01^2 = 1.02, \quad 1.01^{10} = 1.10, \quad 1.01^{70} = 2.01. $$

After 70 generations the cells are twice as long. With a clock that is one percent too short, they have half the length. The timer holds a steady length only if $c f$ is 1 exactly, for ever. No cell can be that exact, and a small change of food or warmth would upset it.

So one test needs no new data at all. Change one number of the model and see what the result does.

::: definition def:f5-15-sensitivity-analysis (Sensitivity analysis) {lean="none: a name for a way of working, with no statement to prove"}
**Sensitivity analysis** changes the numbers and the assumptions of a model, by a little or over the range that the data allow, and compares how much the result changes with each of them.
:::

To compare numbers with different units, use percentages. The sensitivity $s$ of a result to a parameter is

<!-- bhb:allow U002 the two changes are written in words, both are percentages -->
$$ s = \frac{\text{change of the result in percent}}{\text{change of the parameter in percent}}. $$ {#eq:f5-15-sensitivity}

With $s = 1$ the result moves in step with the parameter. With $s$ near 0 the result does not care. If the size of $s$ is much larger than 1, the result stands on a needle.

::: example ex:f5-15-two-sensitivities (The timer and the sizer, one percent each)
*Timer.* The result is the length at birth after 70 generations. Raise $c$ by $1$ percent. The result is multiplied by
$$ 1.01^{70} = 2.007, $$
which is a rise of 101 percent, so $s$ is about 100 (panel (a) of @fig:f5-15-one-percent).

*Sizer.* Each cell divides at $S = 4.548\ \text{µm}$ and the daughter gets $f = 0.464$. So the length at birth is
$$ 0.464 \times 4.548\ \text{µm} = 2.110\ \text{µm}, $$
after 1 generation or 70. Raise $S$ by one percent, to $4.593$ µm:
$$ 0.464 \times 4.593\ \text{µm} = 2.131\ \text{µm}. $$
That is a rise of one percent, so $s = 1$.
:::

::: figure fig:f5-15-one-percent {fig=f5-15-one-percent width=1 alt="Two panels with mean length at birth from 0 to 5 micrometres against generation from 0 to 70. Panel a, timer: from 2.1 micrometres one line climbs to 4.2, one stays level, and one falls to 1.0. Panel b, sizer: three level lines so close together that they are nearly one line at 2.1."}
Both models with their parameter one percent up, as fitted, and one percent down. (a) The timer. (b) The sizer. Lines from the two rules, with no chance in them.
:::

What does a sensitivity of 100 tell you? There are two readings. If you know that the real result is steady, as here, the model is missing something that holds it steady. If you do not know the result, your forecast is worth little until this one number has been measured with great care. In both cases you have learned where to look next.

## Numbers that you chose yourself

A model leans on more than its parameters. Somebody decided which cells count and how a length is read from a picture. Change these choices too.

Take the slope of 0.93 from @sec:residuals-with-a-pattern. A few cells do not divide in time and grow into threads, up to 15.7 µm long. Should they count? Here is the slope at 37 °C under different rules.

| Cells left out | How many | Slope of division length on birth length |
| --- | --- | --- |
| none | 0 | 0.93 |
| births above 3 µm | 292 | 0.82 |
| divisions above 7 µm | 146 | 0.80 |
| the rule of Tanouchi and co-workers for threads | 32 of 11,200 | 0.87 |

The first three lines are our own run. The last one is the slope that the group printed in 2015 for the same lineages [@tanouchi2015]. The interval of 95 percent that they give goes from 0.84 to 0.90. The choice of the cells moves the slope by more than this interval. So an honest report gives the rule for leaving out cells, and shows the result under more than one.

But all four slopes lie far from 2.155 and far from 0. The numbers move with the choice. The verdict on the timer and on the sizer does not.

::: example ex:f5-15-the-outline (A constant that belongs to the method)
The lengths come from the outline of the light in each cell, and a lower threshold gives a longer outline [@tanouchi2017]. Suppose, as a made-up case, that the outline adds $0.2$ µm to each length. The true means would then be $1.911$ µm and $4.348$ µm, and
$$ c = \frac{4.348\ \text{µm}}{1.911\ \text{µm}} = 2.275 $$
in place of 2.155. The factor of the timer moves by 5.6 percent. The slope of 0.93 does not move at all, because a constant shifts the whole cloud and does not turn it.
:::

## One at a time is not enough

It is a habit to change one number at a time, with all others at their best values. That looks at one point of a large room. Two numbers can do together what neither does by itself: if a cell needs *either* of two signals, taking away one of them shows nothing. Andrea Saltelli and co-workers looked at highly cited papers with a sensitivity analysis. In 42 percent of them the inputs had not been explored over their range [@saltelli2019]. So change pairs as well, and use the range that your data allow in place of one percent.

::: check chk:f5-15-half-a-percent
In the timer, take a factor $c$ that is half a percent too large. By what factor are the cells too long after 70 generations, and after 1,000?
:::
