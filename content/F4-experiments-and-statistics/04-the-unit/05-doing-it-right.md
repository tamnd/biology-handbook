---
title: Doing it right
---

The cure is as plain as the fault. Make one number for each unit first, then compare the units. Do not pour the cells into one heap. For each mouse, take the mean of its hundred cells, so you hold three numbers on the treated side and three on the dummy side. Then run your test on those six numbers, with n of three per side. The looks have done their proper work, steadying each mouse's value, and the count rests on the mice, which is where the drug was given.

@fig:f4-04-summarise shows the two steps. First, within each unit, the many looks collapse to one summary, the mean. Second, across units, the summaries are set side by side and compared. The spread you work with is now the spread of the unit summaries, which is the spread of mice, the honest thing. The error bar you draw is built from three numbers, so it is wide, and it tells the truth: three mice is a small study, and the picture should say so.

::: figure fig:f4-04-summarise {fig=f4-04-summarise width=0.85 alt="A two-step diagram. In the first step, headed one number per unit, three rows each show a mouse on the left with a spray of cell dots, an arrow, and a single dot on the right in the colour of that mouse. The three single dots are marked the mean of each mouse. In the second step, headed compare the units, the three dots of the treated mice stand in one column and the three dots of the dummy mice in another column, lower down. Beside each column is its mean with a wide error bar. A bracket under both columns reads n equals three per side. A note at the bottom reads the spread is the spread of mice, not of cells."}
The cure in two steps. First collapse the many looks at each mouse to one number, its mean. Then compare those numbers across mice. The count is the number of mice, and the error bar, built from three numbers, is honestly wide.
:::

This two-step cure is the simplest of a family of right answers, and it is the one to reach for first. When the design is more layered, mice within cages within rooms, or the looks per unit vary a lot in number, a model that holds the levels apart does the same job with more care, by estimating the spread at each level on its own. You will meet such models in Chapter 13 and again in the later volume on models with several levels. For a flat nest of looks within units, the mean per unit gives the same honest answer, and it needs no machinery.

::: example ex:f4-04-worked (Three mice done right)
The treated mice give cell means of 42, 51 and 39 units; the dummy mice give 30, 28 and 35. You now have three numbers per side. The treated mean is 44, the dummy mean 31, a difference of 13. The spread within each side, across the three mice, is what a test weighs the difference against, and with three per side the test is honest about how unsure that is. Had you instead pooled the six hundred cells, the difference of 13 would have come wrapped in a spread built on three hundred, far too tight, and a p value that promised more than three mice can promise.
:::

A few habits keep the unit straight from the start. Name the unit in the plan, before any data, and write beside it the number of units you will run. Record which unit every measurement came from, so the looks can always be traced back and collapsed. Report the number of units, not the number of looks, as the n of the study, and say how many looks went into each unit summary. If a reviewer cannot tell your units from your looks in the figure, redraw it until they can.

The gain from this care is not a tighter result. It is a true one. The honest study of three mice may leave you unsure, and that is the right feeling to leave with, because three mice is not much. The cure does not make the drug work. It makes your confidence match your evidence, which is the whole aim of the volume. When you need more confidence, the answer is more units, more mice, not more looks at the mice you have. How many more is the subject of Chapter 15 [[statistical-power>]].

::: check chk:f4-04-do-it
A worker measures 10 leaves on each of 6 trees, 3 fed and 3 unfed, 60 leaves in all. Write the two steps that analyse this the right way, and say what the n is for the final comparison.
:::

::: check chk:f4-04-more-confidence
Your three-mouse study comes out unsure. A colleague offers to measure 200 cells per mouse instead of 100 to firm it up. Will that help? What should you do instead?
:::
