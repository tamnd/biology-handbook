---
title: Signal over noise
---

Start with the gap. You have a treated group and a control group, you work out the mean of each, and you find that the treated mean sits above the control mean by some amount. That amount, the difference between the two means, is the whole of what you set out to measure. It is the effect of the treatment as the data show it. Call it the signal. The trouble is that the signal is never clean. Even if the treatment did nothing at all, the two means would differ, because the units within a group differ from each other and the luck of the split hands a slightly different set to each group. So a gap on its own cannot tell you the treatment worked. You have to know how large a gap luck would give by chance, and compare.

The size of the gap that luck gives depends on one thing: how spread out the groups are. @fig:f4-11-signal-over-noise shows why. Both panels have the same gap between the means. On the left the two groups are tight, each point close to its own mean, so a gap that wide is hard to reach by luck: you would have to draw, by chance, a treated set that sat almost wholly above the control set. On the right the two groups are spread wide, the clouds overlap, and a gap that wide is easy to reach: shuffle the points between the groups and you would often land a gap as large by chance. Same signal, different noise, different verdict.

::: figure fig:f4-11-signal-over-noise {fig=f4-11-signal-over-noise width=0.95 alt="Two panels, each with a control column and a treated column of points and a line at each mean, with the gap between the means marked by an arrow of the same height in both. The left panel is headed strong, t is large: both columns are tight, the points of each group bunch close to their mean, and the gap is about five times the standard deviation within a group, so the treated points sit wholly above the control points. The right panel is headed weak, t is small: the same two means sit the same distance apart, but each column is spread about eight times as wide, so the two clouds overlap heavily and the gap is a small part of the scatter. A label in each panel gives the t statistic, about eight on the left and about one on the right."}
The same gap, weighed against two different spreads. On the left the groups are tight, the gap is wide against the scatter, and the t statistic is large. On the right the groups are spread, the gap is small against the scatter, and the t statistic is near one. The gap is the same in both; what changed is the noise it is read against.
:::

This gives the shape of the whole test. Take the signal, the gap between the means. Take the noise, a measure of how far the gap could wander from chance. Divide the first by the second. The result is a pure number, free of the units you measured in, that says how many noise-widths of gap you have.

::: definition def:f4-11-t-test (The t test)
The t test compares the means of two groups by weighing the gap between them against the spread within them. It forms one number, the difference of the means divided by a measure of how far that difference could stray by chance, and reads that number against a known curve to find how often chance would give a gap as large. A large value is evidence that the two groups differ by more than luck; a small value is not.
:::

Two things are worth fixing in mind before the formula. First, the noise in the gap is not the spread of the raw measurements. It is the spread of the difference between the two means, which is smaller, and which shrinks as the groups grow. A wide spread of plants can still give a sharp result if you measure enough of them, because the mean of many steadies even when the individuals scatter. The next section builds this measure of noise with care, since getting it right is the heart of the test.

Second, the t test reads the same gap that your eyes read in a plot. Before you compute anything, draw the two groups side by side, as every point or as box plots, the way Chapter 6 set out. The picture shows you at once whether the gap stands clear of the scatter or is lost in it, and it warns you of the trouble a formula cannot see: a group that splits in two, a single far value dragging a mean, a spread that is far wider in one group than the other. The t test puts a number on what the plot shows. It does not replace the look.

::: check chk:f4-11-which-stronger
Two studies each find a gap of 2 centimetres between the treated mean and the control mean. In the first study each group spreads by about 1 centimetre; in the second each group spreads by about 5 centimetres. Which study gives the stronger evidence of a real effect, and why?
:::
