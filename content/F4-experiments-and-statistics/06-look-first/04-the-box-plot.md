---
title: The box plot
---

The box plot draws the five-number summary as a small picture. It was built by Tukey as a way to show the shape of a sample at a glance, without drawing every point, so it holds up when the sample grows into the hundreds [@tukey1977]. Once you can read one, you can take in the middle, the spread and the reach of a group from a drawing the size of a postage stamp, and you can set several groups side by side and compare them in a moment.

@fig:f4-06-box-plot names every part. The box runs from the lower quartile to the upper quartile, so it holds the middle half of the data, and its height is the range of that middle half. The line across the box is the median. A whisker reaches down from the box to the smallest value that is not far out, and a whisker reaches up to the largest such value, each ending in a short cap. A value that sits far beyond the whiskers is drawn as its own point, so it cannot hide.

::: figure fig:f4-06-box-plot {fig=f4-06-box-plot width=0.85 alt="A box plot with every part named, drawn up a scale of value from zero to twenty. A box runs from the lower quartile at five and a half to the upper quartile at eleven, and a thick line across the box at eight marks the median. A thin whisker runs down from the box to the smallest in-range value at two and up to the largest in-range value at twelve, each ending in a short cap. One point sits well above the upper cap, at twenty, labelled a far value. To the right, the same nine measurements are drawn as separate points so the reader can match the box to the data it summarises. Labels point to the lower quartile, the median, the upper quartile, the whiskers and the far value."}
The parts of a box plot, named. The box is the middle half of the data, the line in it is the median, the whiskers reach the near ends, and the lone point above is a far value. The data are the nine measurements of the last section, with the largest moved from 14 out to 20. The same nine measurements sit beside the box as points, so you can match the drawing to the data.
:::

::: definition def:f4-06-box-plot (Box plot)
A box plot draws the five-number summary of a group. The box spans the lower quartile to the upper quartile, a line in the box marks the median, and two whiskers reach out to the smallest and largest values that are not far out. A value well beyond a whisker is drawn as a separate point and called a far value. The plot shows the middle, the spread of the middle half, and the reach of the data, all in one small drawing.
:::

Read a box plot part by part. The line in the box tells you the middle. The height of the box tells you how tight or wide the middle half is: a short box means the middle half is bunched, a tall box means it is spread. The whiskers tell you how far the bulk of the data reach. A lone point past a whisker tells you one value sits apart from the rest, which is a sign to go back and check that measurement before you trust any summary of the group.

The box plot also shows a lopsided shape, which a mean and error bar cannot. If the median line sits low in the box and the upper whisker is long, the data have a long tail reaching up, and the few high values are pulling the mean above the median. If the line sits high and the lower whisker is long, the tail reaches down. A box plot with the median in the centre and whiskers of equal length is a sign of a group that is even on both sides.

::: check chk:f4-06-read-box
A box plot of leaf area has a short box low on the scale, a median line near the bottom of that box, a short lower whisker and a long upper whisker, with two separate points far above. Describe the shape of these leaf areas in words, and say whether the mean area is likely to sit above or below the median.
:::

One warning holds the plot in its place. A box plot drops the single points, so a sample of five is better drawn point by point, as in @sec:show-every-point, where the box would hide more than it shows. The box plot earns its keep when the points are too many to draw, and it pays you back most when you line up several groups on one scale and read their medians, their boxes and their far values together.
