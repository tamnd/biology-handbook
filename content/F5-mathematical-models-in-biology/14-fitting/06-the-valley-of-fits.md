---
title: The valley of fits
---

A colleague in a hurry measures only the three thinnest tubes: 5.2, 10.4 and 20.8. The rates are the ones you know: 8.7, 14.7 and 21.1. The program fits the law without complaint and returns a top speed of 39.7 and a half point of 18.2.

That is nearly the answer of all seven tubes. Is the colleague lucky or right?

## Pairs that fit as well

Ask the data in place of the program. Fix other half points, find the best top speed for each, and look at the three rates that the pair predicts.

| Half point | Best top speed | Rate at 5.2 | at 10.4 | at 20.8 | at 333 |
| --- | --- | --- | --- | --- | --- |
| measured | | 8.7 | 14.7 | 21.1 | (36.4) |
| 12 | 32.2 | 9.7 | 14.9 | 20.4 | 31.1 |
| 18 | 39.5 | 8.9 | 14.5 | 21.2 | 37.5 |
| 30 | 53.6 | 7.9 | 13.8 | 21.9 | 49.2 |

The pair (30, 53.6) misses each of the three rates by less than one millidegree. The pair (12, 32.2) misses by hardly more. With errors of 0.67 you cannot throw either of them out. But at 333 the two pairs differ by 18. The three thin tubes cannot see that far.

The rule of the last section gives a range of 11.9 to 29.4 for the half point. All seven tubes gave 16.0 to 19.9. The colleague was lucky.

## Why the pairs line up

The good pairs are not scattered about. When the half point goes up, the top speed goes up with it. The law shows why. In a thin tube $s$ is small beside $K_\mathrm{M}$, so $K_\mathrm{M} + s$ is nearly $K_\mathrm{M}$, and

$$ v \approx \frac{V_\mathrm{max}}{K_\mathrm{M}}\,s . $$ {#eq:f5-14-thin}

The two parameters appear only as a *ratio*. Double both, and the rate stays the same. The pair (20, 40) and the pair (200, 400) both have the ratio 2. For a tube with 1 unit of sugar the first gives $40/21 = 1.90$ and the second $400/201 = 1.99$.

*In words.* At little sugar nearly each enzyme stands empty. The rate depends on how well an empty enzyme catches a sugar, and the top speed never shows.

Now draw the map of the hiker: half point to the right, top speed upwards, and shade each pair that the data cannot throw out. With all seven tubes the shaded place is a small oval. With the three thin tubes it is a long, narrow valley (@fig:f5-14-valley). *Across* the valley the misfit climbs fast, so the ratio is well known. *Along* it the floor is nearly flat.

::: figure fig:f5-14-valley {fig=f5-14-valley width=1 alt="Two maps with the half point from 0 to 60 to the right and the top speed from 20 to 80 upwards. Panel a, all seven tubes: a small slanted oval round a dot at 17.9 and 39.1. Panel b, the three thinnest tubes: a long, narrow, bent band that starts near 11 and 31 and rises to the right to about 34 and 58, with a dot at 18.2 and 39.7. A dashed band for the two thinnest tubes goes on to the upper right edge of the map."}
Pairs that the data cannot throw out, for errors of 0.67. (a) All seven tubes. (b) The three thinnest tubes, shaded, and the two thinnest, dashed: here the valley leaves the map and has no upper end. Dots: the best pairs. For both parameters at once the misfit may rise by $5.99\,\sigma^2$. Data from [@michaelis1913].
:::

With the two thinnest tubes the valley does not end at all. A half point of 60 with a top speed of 101 is as good as 18 with 40. So is a half point of 1,000. The best pair is still one exact pair, 23.5 and 47.7. The program prints it with four digits, and it means next to nothing.

## Which tube next?

The valley also tells you what to do. Take two pairs from its two ends and ask *where their predictions differ most*. In the table above that is at 333. So the next tube should be thick. For this enzyme one tube at 333 narrows the half point more than ten further thin tubes do.

It works in the other direction too. The three thickest tubes fix the height, and they leave the half point anywhere from 8 to 37. So to find a level, measure where the curve is flat. To find a half point, measure on both sides of it.

This is no special trouble of enzymes. Ryan Gutenkunst and co-workers looked at models of cells from the literature, many with dozens of parameters. In each one some combinations of the parameters were fixed well by data and others hardly at all [@gutenkunst2007]. There is also a comfort. A model can predict well although its single parameters are poorly known. For 8 units of sugar the pair (12, 32.2) gives 12.9 and the pair (30, 53.6) gives 11.3, nearly the same. So the colleague may publish this prediction, and must measure before saying anything about 333.

::: check chk:f5-14-same-ratio
Three students report 10 and 20, 50 and 100, and 60 and 90 for half point and top speed. All tubes had less than 1 unit of sugar. Which two reports can hardly be told apart, and why?
:::

::: check chk:f5-14-logistic-early
Someone fits a crowded growth curve (Chapter 4, Limits to growth) to a culture that has reached a tenth of its room. Which parameter will be well fixed, and which will lie in a valley?
:::
