---
title: The scatter plot
---

Chapter 6 told you to plot one measurement before you tested it, so that the shape of the data could speak. With two measurements for each individual the same rule holds, and the plot that shows two measurements at once is the first thing to draw. Put the first measurement along the bottom and the second up the side. Each individual becomes one point, placed at its pair of values. The cloud of points is the picture of how the two measurements go together.

::: definition def:f4-14-scatter-plot (The scatter plot)
A **scatter plot** draws two measurements of each individual as one point, the first measurement, $x$, along the horizontal axis and the second, $y$, up the vertical axis. One point stands for one individual. The pattern of the cloud shows how the two measurements go together: whether they rise together, fall against each other, or show no link.
:::

Read a scatter plot by three features, in order. The first is direction. When the cloud climbs from lower left to upper right, the two measurements rise together, and the link is positive. When it falls from upper left to lower right, one measurement rises as the other drops, and the link is negative. When the cloud has no tilt, the two measurements show no straight-line link. The second feature is form: do the points follow a straight line, a curve, or no clear path? This chapter is about the straight-line case, so the rest rests on the cloud looking like a tilted line and not a bend. The third feature is strength: do the points sit in a tidy row, or scatter in a loose cloud around the trend? A tidy row says the first measurement pins down the second; a loose cloud says it only leans on it.

Here is the running example of the chapter. On five evenings you record the air temperature and count the chirps a snowy tree cricket, *Oecanthus fultoni*, makes in 15 seconds. Here each evening is one individual, its two measurements are a pair, and the five pairs are below. The numbers are made up so that the sums come out whole. They rise at close to the rate that Amos Dolbear reported for a tree cricket in 1897, which comes to about 1.8 chirps in 15 seconds for each degree [@dolbear1897].

::: example ex:f4-14-the-data (The cricket data)
The five evenings gave these pairs of air temperature in degrees Celsius and chirps in 15 seconds: (14, 26), (16, 31), (18, 33), (20, 37) and (22, 43). The first number of each pair goes along the bottom and the second up the side, so the coolest evening sits low on the left at 14 degrees and 26 chirps, and the warmest sits high on the right at 22 degrees and 43 chirps. Plotted, the five points climb from lower left to upper right in a near-straight row. The direction is positive, the form is a line, and the strength looks high, since the points sit close to a single rising path.
:::

@fig:f4-14-scatter draws the five points on labelled axes. The cloud climbs to the right, and it is tight: you could lay a ruler through the points and miss each by little. That reading, direction positive and strength high, is what the next two sections turn into numbers. The plot comes first for the same reason as in Chapter 6: a number that stands for a straight-line link is safe to compute only once your eyes have checked that the cloud is in fact a tilted line and not a curve or a lone point dragging the rest.

::: figure fig:f4-14-scatter {fig=f4-14-scatter width=0.9 alt="A scatter plot on labelled axes. The horizontal axis is air temperature in degrees Celsius from ten to twenty-four, the vertical axis the number of chirps in fifteen seconds from twenty to forty-five. Five points climb steadily from the lower left, at fourteen degrees and twenty-six chirps, to the upper right, at twenty-two degrees and forty-three chirps. The points sit close to one straight rising path, a tight cloud. No line is drawn through them yet."}
The five evenings, one point for each. Read the direction first, then the form, then the strength. No line is drawn yet, because the eye should judge the cloud before any number does.
:::

::: check chk:f4-14-read-direction
For each pair of measurements, say whether you expect the scatter plot to climb, to fall, or to show no clear tilt: the height of a plant and its mass; the air temperature and the time a person's heating stays on; the day of the week and the length of a fish.
:::

A scatter plot also warns you before a number can. A single point far from the rest, an outlier, can pull a straight-line summary toward itself, and a plot shows it where a lone number would hide it. A cloud that bends, rising then falling, is no straight-line link at all, however you measure it, and only the plot tells you so. So the scatter plot is not a step you take before the real work. It is the check that decides whether the straight-line tools of this chapter fit the data at all.
