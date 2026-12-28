---
title: The correlation coefficient
---

The scatter plot shows the strength of a straight-line link, but the eye is a poor judge of it and no two readers agree on a word like tight. One number settles the matter. It must not depend on the units, so that a link between temperature and chirps can be set beside a link between leaf length and width. The way to drop the units is the way of Chapter 7: measure each value not in its own unit but in standard deviations from its mean.

Take one measurement, say the temperature. Subtract its mean and divide by its standard deviation, and the value becomes a pure number: how many standard deviations above or below the mean it sits. Do the same for the chirp rate. Now each point has two standardised values, one for each axis, and both are free of units. When the two measurements rise together, a point above its mean on one axis tends to sit above its mean on the other, so the two standardised values share a sign and their product is positive. When the two measurements fall against each other, the standardised values differ in sign and their product is negative. The mean of these products, taken across the $n$ individuals, is the number that measures the link. As with the variance, the sum is divided by $n - 1$ and not by $n$.

::: definition def:f4-14-correlation (The correlation coefficient)
The **correlation** coefficient $r$ measures how tightly the points of a scatter plot follow a straight line. It is the mean product of the standardised values of the two measurements,
$$ r = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2 \; \sum (y_i - \bar{y})^2}}, $$
where $\bar{x}$ and $\bar{y}$ are the means of the two measurements. The $n - 1$ of the mean and the $n - 1$ inside the two standard deviations cancel, so none is left in the formula. The number carries no units, and it runs from $-1$ to $1$.
:::

Read $r$ by its sign and its size. The sign gives the direction: a positive $r$ for a cloud that climbs, a negative $r$ for a cloud that falls. The size gives the strength. At $r = 1$ every point sits exactly on a rising straight line, and at $r = -1$ every point sits exactly on a falling one. At $r = 0$ the cloud has no straight-line tilt, so knowing one measurement tells you nothing straight-line about the other. Most real data sit between, say $r = 0.8$ for a tight climbing cloud or $r = -0.3$ for a loose falling one. @fig:f4-14-correlation-strength shows five clouds with their values, from a tidy falling row at $-1$, through a shapeless blob at $0$, to a tidy climbing row at $1$, so you can match a value to a picture.

::: figure fig:f4-14-correlation-strength {fig=f4-14-correlation-strength width=1 alt="Five small scatter plots in a row, each with ten points and marked with a correlation value. At minus one the points sit exactly on a falling straight line. At minus nought point five they fall loosely, with much scatter about the trend. At zero they make a shapeless blob with no tilt. At nought point five they climb loosely. At one they sit exactly on a rising straight line. The tilt goes from falling to flat to rising, and the scatter is least at the two ends and greatest in the middle."}
Five clouds of ten made-up points, each built to have the correlation written above it. The two end clouds are exact lines. Look at how loose a cloud with $r = 0.5$ still is: the tilt is there, but one measurement says little about the other.
:::

::: example ex:f4-14-work-out-r (The correlation of the cricket data)
Work from the five pairs. The temperatures have mean $\bar{x} = 18$, so their deviations are $-4, -2, 0, 2, 4$, which square and add to $\sum (x_i - \bar{x})^2 = 40$. The chirp rates have mean $\bar{y} = 34$, so their deviations are $-8, -3, -1, 3, 9$, which square and add to $\sum (y_i - \bar{y})^2 = 164$. Multiplying each temperature deviation by the chirp deviation of the same evening gives $32, 6, 0, 6, 36$, which add to $\sum (x_i - \bar{x})(y_i - \bar{y}) = 80$. So the correlation is $r = 80 / \sqrt{40 \times 164} = 0.99$. The value is close to $1$, which says the points sit almost on a single rising line, as the plot showed.
:::

An $r$ of 0.99 is near the top of the range, so the chirp rate rises with the temperature almost without scatter. Note what $r$ does not carry. It has no units, so it does not say how many more chirps come with each degree; that is the slope of the next section. It says only how tightly the points hold to a line, not how steep that line is. A gentle line and a steep line can both have $r = 1$, so long as the points sit on them without scatter. The correlation measures the tightness of the link, and the line measures its size.

::: check chk:f4-14-read-r
Three studies report correlations of $r = 0.05$, $r = -0.8$ and $r = 0.9$. For each, say in one sentence what it tells you about the direction and the strength of the straight-line link between the two measurements.
:::

One trap hides inside $r$. A value near $0$ rules out a straight-line link, but not every link. Points that lie on a tidy curve, rising then falling, can give $r$ near $0$ while the two measurements go together as closely as you like. The correlation sees only the straight-line part of a link, which is why the scatter plot comes first: a small $r$ means no straight line, not no link, and the plot tells the two apart.
