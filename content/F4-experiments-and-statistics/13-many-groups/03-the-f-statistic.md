---
title: The F statistic
---

The two spreads of the last section are now two numbers, each a variance: the between-group mean square and the within-group mean square. One test statistic carries the whole comparison, and it is their ratio.

::: definition def:f4-13-f-statistic (The F statistic)
The **F statistic** is the ratio of the between-group mean square to the within-group mean square,
$$ F = \frac{s^2_\mathrm{B}}{s^2_\mathrm{W}}, $$
where $s^2_\mathrm{B}$ is the variance of the group means around the grand mean and $s^2_\mathrm{W}$ is the variance of the measurements around their own group means. It measures how large the spread between the groups is next to the spread within them. The statistic is named for Ronald Fisher.
:::

Read the ratio by its two limiting cases. When the treatments do nothing, the group means scatter only by the wobble that within-group variation already forces on them, so the between-group spread is about the same size as the within-group spread, and the ratio is near one. When the treatments act, they push the group means apart on top of that wobble, so the between-group spread grows while the within-group spread stays put, and the ratio climbs above one. A value near one says the groups look no more spread than chance within-group variation would make them. A large value says the groups are further apart than within-group variation can explain on its own.

::: example ex:f4-13-work-out-f (Working out F for the four groups)
Within each group the five deviations from the group mean are $-2, -1, 0, 1, 2$, so each group contributes $(-2)^2 + (-1)^2 + 0^2 + 1^2 + 2^2 = 10$ to the within-group sum of squares, and the four groups give $4 \times 10 = 40$ in all. The within-group mean square is this sum over its degrees of freedom, $40 / 16 = 2.5$. For the between-group part, the group means 13, 17, 15 and 21 deviate from the grand mean 16.5 by $-3.5, 0.5, -1.5$ and $4.5$; squaring, weighting each by the group size 5 and adding gives $5 \times (12.25 + 0.25 + 2.25 + 20.25) = 175$. The between-group mean square is $175 / 3 = 58.3$. So the F statistic is $F = 58.3 / 2.5 = 23$.
:::

An F of 23 is far above one. The spread between the four feeds is more than twenty times the spread within a feed, so within-group variation on its own cannot explain gaps that wide. The eye already read this in the opening plate, where the group means sat far apart next to the tight bunch of each group; the F statistic is that reading in one number. Note that the statistic is a pure ratio of two variances in the same units, square centimetres over square centimetres, so it carries no units of its own. That is why one F can be compared across studies that measured different things.

::: check chk:f4-13-read-f
Two studies each run an analysis of variance. The first reports an F of 1.1, the second an F of 9.0. In one sentence each, say what the two values suggest about whether the groups in each study differ.
:::

A large F is a strong hint, but it is not yet a p value. How large is large enough depends on how many groups you had and how many plants, because a ratio of two estimates wobbles more when each estimate rests on fewer numbers. To turn F into a probability you need the two degrees of freedom, which is the next section.
