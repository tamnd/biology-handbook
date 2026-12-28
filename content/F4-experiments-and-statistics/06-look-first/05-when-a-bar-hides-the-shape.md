---
title: When a bar hides the shape
---

The bar chart with an error bar is the most common plot in biology, and for a group of measurements it is often the worst. A bar shows one number, the mean, as a height, and the error bar adds one more, a measure of spread. Two numbers cannot hold the shape of a group, so a bar throws the shape away. The trouble is that it throws it away quietly. The bar looks tidy and complete, and the reader has no way to tell, from the bar, that anything is missing.

@fig:f4-06-same-bar-four makes the point as sharply as it can be made. The right panel shows four groups, A, B, C and D, drawn as every point. Group A is a bell, with most of its points near the mean. Group B is spread evenly across the whole range. Group C is two clumps with a gap in the middle. Group D sits low with one far point that drags its mean up. The four groups could hardly look more different. The left panel shows the same four groups as bars with error bars, and the four bars are identical. Same mean, same spread, same bar, four shapes a reader would never guess.

::: figure fig:f4-06-same-bar-four {fig=f4-06-same-bar-four width=1 alt="Two panels about four data sets A, B, C and D. The left panel, headed the bars, shows four bars of equal height rising to a mean of ten, each with the same error bar, so the four groups look identical. The right panel, headed the data, shows the same four groups as columns of points up the same scale. Group A is a bell from about five to about fifteen, with most of its points near ten. Group B is spread evenly from about six to fourteen. Group C splits into two clumps, one near seven and one near thirteen, with a gap at ten. Group D sits near nine with one far point near seventeen that drags the mean up to ten. Same mean, same spread, same bar, four different shapes."}
Four data sets with the same mean and the same spread, so the same bar on the left, yet four different shapes on the right. The bars cannot tell A, B, C and D apart; the points can.
:::

This is not a trick of made-up numbers. Anscombe built four small data sets that share the same mean, the same spread and even the same fitted line, yet look wholly different when you plot them, to show that summaries agree while the data disagree [@anscombe1973]. Weissgerber and her colleagues went through the journals and found the bar chart of group data everywhere, hiding small samples, hiding clumps, hiding the odd value, and argued that for such data you should show every point or a box plot instead [@weissgerber2015].

::: check chk:f4-06-same-bar
Two classes sit the same test and both have a mean mark of sixty with the same spread, so their bars are identical. One class had every pupil near sixty. The other had half the pupils near forty and half near eighty. Sketch, in words, the strip plot of each class, and say what the identical bars hid.
:::

The lesson is not that the mean is useless. The mean is a fine summary of a group that is one even hump, and for such a group a bar with an error bar is honest. The lesson is that you cannot know the group is one even hump until you have looked, and the bar is drawn in a way that stops you looking. So the order matters. You plot every point, or draw a box plot, and look at the shape. If the shape is one even hump, you may then report a bar or a mean with a clear conscience. If it is not, the plot has saved you from a summary that would have lied.

This closes the loop the chapter opened. A single number hides the shape, a bar hides the shape, and the cure for both is the same: look first. Draw every point for a small sample, draw a box plot for a large one, and read the middle, the spread and the far values with your own eyes before any test turns the data into a decision.
