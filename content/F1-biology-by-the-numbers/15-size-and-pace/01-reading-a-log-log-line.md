---
title: Reading a log-log line
---

The whole chapter rests on one picture, a straight line on two logarithmic axes, so the first task is to learn to read it. Chapter 1 drew a logarithmic axis for size: equal steps along it stand for equal factors of ten, so that the marks read one, ten, a hundred, a thousand, and a millimetre sits as far from a micrometre as a metre sits from a millimetre. A log-log chart uses such an axis for both directions at once, the across and the up. It is the natural chart for biology, because the quantities of life, from the mass of a cell to the mass of a whale, run across many factors of ten, and only a logarithmic axis can hold them all on one page.

On such a chart a power law draws a straight line. A power law is a rule of the form

$$ y = a\, x^{b}, $$

where $x$ and $y$ are the two quantities, $a$ is a constant, and $b$ is the exponent. Take the logarithm of both sides and the rule becomes

$$ \log y = \log a + b \log x, $$

which is the equation of a straight line in $\log x$ and $\log y$, with slope $b$ and height $\log a$. So a power law, bent though it looks on ordinary axes, lies straight on logarithmic ones. The reverse holds too, and this is the working rule of the chapter: when a set of points falls along a straight line on a log-log chart, the two quantities obey a power law, and the slope of the line is the exponent. The scaling of body traits with size, where one trait rises as a fixed power of another, is called [[allometric-scaling>]], and the log-log line is the tool that reads it.

The slope is the number that matters, so learn to read it off the line. The slope is the rise over the run, counted in factors of ten. Go one step across, one factor of ten in $x$, and read how far the line climbs: one step up, a factor of ten in $y$, is a slope of one; half a step up is a slope of one half; three-quarters of a step up is a slope of three quarters. A slope of one means $y$ keeps pace with $x$, doubling when it doubles. A slope less than one means $y$ lags behind, growing by a smaller factor than $x$. A slope of zero is a flat line, $y$ holding steady whatever $x$ does. The whole argument of this chapter is a dispute over one slope, whether it is three quarters or two thirds, so the habit of reading a slope off a line is the habit to build first.

::: estimate est:f1-15-slope (Reading a slope off a line)
Two quantities are plotted on a log-log chart. As $x$ runs from 10 to 1000, a factor of 100, the line climbs from $y = 2$ to $y = 20$, a factor of 10. The run is two steps of ten and the rise is one step of ten, so the slope is
$$ b = \frac{\log 10}{\log 100} = \frac{1}{2}. $$
The power law is $y = a\, x^{1/2}$: $y$ rises as the square root of $x$. Check it against the points. At $x = 10$, $x^{1/2} \approx 3.16$ and $y = 2$, so $a \approx 0.63$; at $x = 1000$, $a\, x^{1/2} \approx 0.63 \times 31.6 \approx 20$, which matches. A slope read off the line fixes the exponent, and the exponent fixes the law.
:::

A word of care comes with the tool. A log-log chart is forgiving, almost too forgiving: it straightens curves, hides scatter, and makes a loose cloud of points look like a firm law. Two slopes that differ by a little, three quarters and two thirds, draw lines so close that the eye cannot tell them apart over a small range of mass, and only across many factors of ten does the gap open wide enough to see. So the log-log line is a tool to respect, not to trust blindly. Read the slope, but ask how far the points reach, how much they scatter about the line, and whether a small change of slope would fit them just as well. The chapter uses the tool to state a law and then, honestly, to show how hard it is to pin the law's one number down.

::: check chk:f1-15-read-slope
On a log-log chart, a line climbs by a factor of 1000 as the horizontal quantity rises by a factor of 10000. What is the slope, and what power law does it stand for? What would a slope of one, and a slope of zero, each mean?
:::
