---
title: Data the fit has not seen
---

At the end of a school year a teacher does not set the exercises that the class has done in the lesson. A student who learned the answers by heart would shine. A model can learn answers by heart too, if it has enough parameters.

Suppose that somebody defends the timer: "Each lineage has a clock of its own. Fit one factor $c$ for each lineage, and the misses will shrink." That is 160 factors in place of one. Try it. Take the first few cells of each lineage for the fit, and keep all later cells aside.

| Cells of each lineage in the fit | One $c$ for all: miss on seen cells | on unseen cells | One $c$ for each lineage: miss on seen cells | on unseen cells |
| --- | --- | --- | --- | --- |
| 1 | 0.52 | 0.79 | 0.00 | 0.94 |
| 3 | 0.78 | 0.78 | 0.68 | 0.88 |
| 10 | 0.78 | 0.78 | 0.77 | 0.79 |

The numbers are typical misses in µm, from our own run on the open data. Read the first line. With one cell from each lineage, a factor for each lineage fits that cell exactly. The miss is zero, as good as a fit can be. On the cells that came later the same model does worse than the model with one factor. It took the chance of single cells for a property of the lineage.

With more parameters a fit can come nearer to the data that it sees. It cannot come further away, because the old values are still allowed. So a small miss on seen data does not show that a richer model is better. The miss on unseen data does. Fitting the noise in this way is called overfitting.

## How to keep data unseen

Decide what you put aside before you fit, and look at it once. If you change the model after each look, the data are no longer unseen.

Put aside whole units and not single dots. The cells of one lineage are relatives. The length at birth of a daughter resembles the length at birth of her mother. If you put every second cell aside, the fit has seen the mother and the daughter of each cell in the test, and the test is too kind. So split by lineage.

Here is that test for the timer and the sizer. Fit both on half of the lineages, 5,520 cells, and try them on the other half. The timer misses by 0.78 µm on seen and on unseen cells. The sizer misses by 0.71 and by 0.73. Neither gets worse, because one parameter has no room for noise.

But both models are wrong, as the residual plots have shown. So this kind of unseen data finds a model that has learned by heart. It does not find a model that fails everywhere in the same way. For that you need data of another kind.

## Another place, another question

**Another temperature.** Take $c = 2.155$ from 37 °C and use it at 27 and 25 °C without a new fit. On average it misses the length at division by only 0.03 and 0.04 µm. But you know by now that this agreement could not fail: in each steady lineage $c f$ is 1, and the share $f$ is nearly the same at all three temperatures. Now look at the residuals. At 27 and at 25 °C they fall from short births to long ones, by about 1.1 µm for each micrometre, almost as at 37 °C. The pattern comes back in new cells at another temperature, so it was no accident.

**Another question.** The strongest test asks for something that nobody used in the fit. The timer was fitted to two means. Ask it for the spread between lineages after 68 generations.

In the timer each generation multiplies the length by $c f$, which is 1 on average, times a factor of chance. Nothing in the rule remembers which length was normal. A cell that is born 20 percent too long has daughters that are too long, and they have such daughters again. The chances add up as in a [[random-walk>]].

::: example ex:f5-15-spread-of-the-timer (How far apart the lineages should be)
From one birth to the next, the natural logarithm of the length changes by chance, with a [[standard-deviation>]] of $0.157$ at 37 °C. If the changes are independent, their squares add, and after $68$ generations the standard deviation is
$$ 0.157 \times \sqrt{68} = 1.29. $$
Turn this back into a factor:
$$ \exp(1.29) = 3.6. $$
So about two lineages out of three should lie within a factor of 3.6 above or below the middle, and one in three still further out. The two curves of @fig:f5-15-lineages-apart are this band.
:::

::: figure fig:f5-15-lineages-apart {fig=f5-15-lineages-apart width=1 alt="Length at birth on a logarithmic axis from 0.5 to 10 micrometres against generation from 1 to 69. Two curved lines spread like a trumpet from 2.1 micrometres to 0.58 and 7.7. Columns of dots for the lineages stay within a level band between about 1.5 and 4 all the way."}
Length at birth of 160 lineages at 37 °C, in one generation out of four. The axis is logarithmic. The two lines hold two thirds of the lineages if the timer is right. Data from [@tanouchi2017].
:::

The dots show what happened. In generation 69 the shortest cell at birth was 1.49 µm long and the longest 3.70 µm. The standard deviation of the logarithm is 0.157, a factor of 1.17, about the same as in the first generations. The lineages do not part. Something in the cell remembers what is normal, and the timer has no such thing.

The timer got the means right and this wrong. The means were part of the fit, and the spread was not.

::: check chk:f5-15-which-unseen
You fit a curve to the heights of 30 children, each measured once a year from age 6 to 12. You want to know how well it foretells a child whom you have not met. Which do you put aside: one year of each child, or all years of some children? What if you want to know how well it does for age 13?
:::

::: check chk:f5-15-spread-after-sixteen
How far apart does the timer let the lineages drift in 16 generations, as a factor? Use 0.157 for one generation.
:::
