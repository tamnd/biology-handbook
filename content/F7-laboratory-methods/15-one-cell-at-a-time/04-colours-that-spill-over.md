---
title: Colours that spill over
---

Hold a leaf before a lamp and look at it through a yellow sheet of plastic. The leaf is green, and you still see it, for green leaves give some yellow light too. A detector behind a yellow window has the same trouble. It sees whatever light comes through the window, and it has no way to know which dye sent it.

With two dyes you want to ask two questions about one cell. Does it carry the first protein? Does it carry the second? You mark one green and one yellow. Then you find that the cells with green dye and nothing else seem to be a bit yellow as well.

## One dye, two windows

A glowing dye gives its light over a range of colours, with one peak and a long tail to the red side. A window lets one band of the colours through. The tail of the green dye reaches into the yellow window.

::: definition def:f7-15-spillover (Spillover of a dye) {lean="none: a measured property of a dye and a detector"}
The **spillover of a dye** is the share of its light that falls into the window of another dye. It belongs to the dye together with the windows, the detectors and their settings.
:::

How large is it? Measure cells that carry one dye and no other. Of 100 units of light from our green dye 80 fall into the green window and 20 into the yellow one. Of 100 units from the yellow dye 90 fall into the yellow window and 10 into the green one. These are made-up numbers, chosen so that you can calculate with them. @fig:f7-15-spillover shows them.

| Of 100 units from | green window | yellow window |
| --- | --- | --- |
| the green dye | 80 | 20 |
| the yellow dye | 10 | 90 |

Read the table by rows. Each row is one sample with one dye. No row can be measured with a cell that has both. This is why the controls with one colour are not a formality: they *are* the table.

::: figure fig:f7-15-spillover {fig=f7-15-spillover width=1 alt="On top two curves over the colour of light: a green dye and a yellow dye. A line parts the green window from the yellow window. Of the green dye 80 of 100 units fall into the green window and 20 into the yellow one; of the yellow dye 10 and 90. Below two plots of dots with four groups. Before the correction the groups lean towards each other, after it they stand at the corners of a square."}
Two dyes whose light overlaps. Above, the light of each dye and the two windows. Below, four groups of cells before and after the correction: no dye, green, yellow, and both. Made-up numbers.
:::

## Two equations for two unknowns

A cell sends out $g$ units of light from the green dye and $y$ units from the yellow one. The two windows read
$$ G = 0.8\,g + 0.1\,y, \qquad Y = 0.2\,g + 0.9\,y. $$ {#eq:f7-15-windows}
In words: the green window sees most of the green dye and a little of the yellow, and the yellow window the other way round. You have $G$ and $Y$. You want $g$ and $y$.

::: derivation der:f7-15-unmix (Take the spill out) {lean="none: two linear equations with numbers of an example"}
Remove $y$ first. Take nine times the first equation and subtract the second one:
$$ 9G - Y = 7.2\,g - 0.2\,g + 0.9\,y - 0.9\,y = 7\,g. $$
Now remove $g$. Take four times the second equation and subtract the first one:
$$ 4Y - G = 0.8\,g - 0.8\,g + 3.6\,y - 0.1\,y = 3.5\,y. $$
So the light of each dye is
$$ g = \frac{9G - Y}{7}, \qquad y = \frac{2\,(4Y - G)}{7}. $$ {#eq:f7-15-unmix}
:::

The name for this step in the papers is *compensation*. Michael Loken, David Parks and Leonard Herzenberg did it with two dyes on cells of the mouse in 1977 [@loken1977].

::: example ex:f7-15-one-cell-corrected (One cell, corrected)
A cell reads 850 in the green window and 650 in the yellow one. Then
$$ g = \frac{9 \times 850 - 650}{7} = \frac{7000}{7} = 1000 $$
and
$$ y = \frac{2 \times (4 \times 650 - 850)}{7} = \frac{3500}{7} = 500. $$
Put them back to test it. The green window must read $0.8 \times 1000 + 0.1 \times 500 = 850$, and the yellow one $0.2 \times 1000 + 0.9 \times 500 = 650$. It fits. Before the correction the two colours looked nearly equal. The cell has twice as much light from the green dye.
:::

Now take a cell with green dye and nothing else, $g = 1000$. It reads 800 and 200. Without the correction the 200 look like a weak yellow. With it, $y = 2 \times (4 \times 200 - 800)/7 = 0$.

## What the correction cannot give back

The dots of a cell with one colour do not all land on zero. They scatter round it, some of them below zero. Is that a mistake?

No. Light comes in portions, and a detector counts them. Say that our units are counted portions. A count of 800 then wobbles by about $\sqrt{800} = 28$ from one cell to the next, and a count of 200 by about 14. The correction subtracts the middle values, and the wobble stays.

::: estimate est:f7-15-noise-after (How wide is zero?)
For the green cell the yellow light is $y = (8Y - 2G)/7$. The wobbles add up as squares, as Volume F4 showed for a difference:
$$ \frac{\sqrt{(8 \times 14)^2 + (2 \times 28)^2}}{7} = \frac{125}{7} = 18. $$
A cell with no yellow dye reads 0, give or take 18. A cell with no dye at all reads 0 with hardly any wobble. So a line for "yellow" that comes from cells without a dye is too low for cells that are bright green.
:::

That is why the cloud of the green cells is wider in the yellow direction, even after a perfect correction. Mario Roederer showed where this width comes from, and that it is no sign of a wrong correction [@roederer2001]. The way out is one more control: cells with all dyes but one. For two dyes these are the cells with green only.

What is measured here, and what is assumed? Measured is the light in two windows. Assumed is that the table of shares is the same in each cell, and that the light of the two dyes adds up. This fails when the settings of a detector were changed after the controls. It fails when a detector is so full of light that it counts no more. And it fails when a dye falls apart between the control and the sample.

::: check chk:f7-15-both-or-one
A cell reads 820 in the green window and 380 in the yellow one. Use @eq:f7-15-unmix. Which dyes does it carry, and in which amounts?
:::

::: check chk:f7-15-wrong-control
A group has two dyes. As controls they measured cells with no dye and cells with both. Which number of the table can they not know?
:::
