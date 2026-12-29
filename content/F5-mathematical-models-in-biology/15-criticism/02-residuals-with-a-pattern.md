---
title: Residuals with a pattern
---

Go back to the first cell and look at it minute by minute (@fig:f5-15-one-rod). Nine of its 33 pictures give the second line of the table below. A straight line that starts at 1.95 µm and climbs 0.080 µm each minute comes close to all of them. For the 33 pictures together such a line explains 96 percent of the variation in length. Many reports would stop there.

Take one more step. For each picture write down the measured length minus the length on the line. This difference is the residual. Volume F4 has it in the chapter Lines: above zero the point lies over the line, below zero under it.

| Minute | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Measured (µm) | 2.10 | 2.40 | 2.55 | 2.72 | 3.06 | 3.47 | 3.74 | 4.24 | 4.73 |
| On the line (µm) | 1.95 | 2.27 | 2.59 | 2.91 | 3.23 | 3.55 | 3.87 | 4.19 | 4.51 |
| Residual (µm) | $+0.15$ | $+0.13$ | $-0.04$ | $-0.19$ | $-0.17$ | $-0.08$ | $-0.13$ | $+0.05$ | $+0.22$ |

Read the signs of the last line from left to right: two plus, five minus, two plus. Errors of measurement would jump about. These run in a bowl. A straight line grows by the same length each minute, and the cell grows faster as it gets longer.

::: figure fig:f5-15-one-rod {fig=f5-15-one-rod width=1 alt="Panel a: 33 dots for the length of one cell from 2.1 to 4.7 micrometres in 32 minutes, with a straight line through them. Panel b: the residuals of the line on a scale from minus 0.3 to 0.3. They are above zero up to minute 6, below zero from minute 7 to 26, and above zero at the end: a bowl."}
One cell at 37 °C, one dot for each picture. (a) The line seems to fit. (b) The same dots with the line taken away and the scale stretched. Data from [@tanouchi2017].
:::

::: definition def:f5-15-residual-plot (Residual plot) {lean="none: a way of drawing, with no statement to prove"}
A **residual plot** shows the residuals of a model, one dot for each measurement, against something that can be read before the outcome. This can be the time, a dose, the size at the start or the order of the work.
:::

The plot takes away what the model explains and shows what is left. If the model has caught the pattern of the data, what is left is a level band about zero with no pattern of its own.

A curve that grows by 2.5 percent each minute from 2.10 µm does better on this cell. Its typical miss is 0.09 µm in place of 0.16 µm. But its residuals still have a shallow bowl. Perhaps a cell does not grow at one fixed percentage. Kar and co-workers found from single cells that growth in the later part of a life is faster than that [@kar2021]. Or the outline that a computer draws round the cell adds a little to each length. One cell cannot tell.

## Four shapes to know

@fig:f5-15-four-patterns has the shapes that you meet most often.

::: figure fig:f5-15-four-patterns {fig=f5-15-four-patterns width=1 alt="Four small residual plots with a zero line, each with about 25 dots. Panel a: a level band of dots. Panel b: a band that falls from upper left to lower right. Panel c: dots high at both ends and low in the middle. Panel d: dots that spread wider and wider to the right."}
Four residual plots with made-up numbers. (a) A level band: nothing left to see here. (b) A slope: the model leaves out an effect of the thing on the axis. (c) A bowl: the curve has the wrong bend. (d) A fan: large values miss by more, so they should count for less in the fit.
:::

There is a fifth sign with no shape. In the order of the work, neighbours can resemble each other: ten plus signs in a row, then ten minus signs. Then something drifts, such as the warmth of the room, and the measurements are not independent.

## The clock on trial

What could the length at division depend on, apart from the factor $c$? The first thing to try is the length at birth. Sort the 11,040 cells by it and cut them into ten groups of 1,104. Here are five of the ten.

| Group | Birth (µm) | Division (µm) | Timer: $2.155 \times$ birth | Residual (µm) | Minutes |
| --- | --- | --- | --- | --- | --- |
| 1, the shortest | 1.68 | 4.23 | 3.62 | $+0.61$ | 37.7 |
| 3 | 1.89 | 4.36 | 4.07 | $+0.29$ | 34.9 |
| 5 | 2.02 | 4.44 | 4.35 | $+0.09$ | 33.1 |
| 8 | 2.23 | 4.61 | 4.81 | $-0.20$ | 30.8 |
| 10, the longest | 2.92 | 5.28 | 6.29 | $-1.01$ | 25.6 |

The residuals fall from $+0.61$ to $-1.01$ (panel (a) of @fig:f5-15-timer-and-sizer). A cell that is born short grows by more than the factor 2.155, and one that is born long grows by less. The last column shows why: short cells take 38 minutes and long ones 26. The clock does not run for the same time in each cell, and the time depends on the length. That is what the timer said could not happen.

::: figure fig:f5-15-timer-and-sizer {fig=f5-15-timer-and-sizer width=1 alt="Two residual plots against length at birth from 1.2 to 3.6 micrometres, with a zero line, a cloud of small pale dots and ten larger dots for groups. Panel a, timer: the ten dots fall from plus 0.6 to minus 1.0. Panel b, sizer: they climb from minus 0.3 to plus 0.7."}
Residuals of two models at 37 °C against the length at birth. Large dots are means of ten groups of 1,104 cells, small dots are single cells, one in twenty of all. A few single cells lie outside the frame. Data from [@tanouchi2017].
:::

Is the opposite idea better? Let the cell have a ruler in place of a clock.

::: model mod:f5-15-sizer (The sizer) {lean="none: a set of assumptions about cells, with no statement to prove"}
*Assumptions.* Each cell grows until it reaches one fixed length $S$ and then divides, whatever its length at birth. What differs from cell to cell is chance.

*The rule.*
$$ L_d = S. $$ {#eq:f5-15-sizer}

*Where it fails.* A cell that is born longer than $S$ would have to divide at once.
:::

The best $S$ is the mean length at division, 4.55 µm. It gives the same three means as the timer. The residuals of the five groups are $-0.32$, $-0.19$, $-0.11$, $+0.06$ and $+0.73$, and now they climb (panel (b) of @fig:f5-15-timer-and-sizer). Long cells divide at a longer length than short ones. So the sizer misses as well, in the opposite direction.

You can put both into one number. Draw the line of least squares for the length at division against the length at birth. The timer needs a slope of 2.155 and the sizer a slope of 0. The 11,040 cells give 0.93.

::: pitfall pit:f5-15-one-number (One number for the whole misfit)
The typical miss, the root of the mean square of the residuals, is 0.78 µm for the timer and 0.72 µm for the sizer. From these two numbers you would call the sizer a little better and learn nothing else. The two plots say that both are wrong and in which direction each one fails. Francis Anscombe made the same point in 1973 with four sets of numbers that share a mean, a slope and a correlation, and that look nothing alike when drawn [@anscombe1973].
:::

::: check chk:f5-15-sizer-residuals
Groups 2 and 9 have a mean birth of 1.82 and 2.36 µm and a mean division of 4.29 and 4.78 µm. Find the residuals of the timer and of the sizer for both. Do they fit the two patterns?
:::

::: check chk:f5-15-name-the-shape
You test a thermometer on five baths of known temperature. The residuals are $-0.1$, $-0.1$, 0.0, $+0.1$ and $+0.2$ °C in the order in which you took the readings. Plotted against the temperature of the bath they show no order. What do you suspect?
:::
