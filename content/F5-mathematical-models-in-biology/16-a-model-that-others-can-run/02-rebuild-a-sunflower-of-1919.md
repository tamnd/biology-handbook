---
title: Rebuild a sunflower of 1919
---

One May, more than a hundred years ago, young sunflowers stood in a field in Riverside, California. H. S. Reed and R. H. Holland put a mark of ink on each stem, 10 centimetres below its tip. Then they came back each seven days until August and measured from the mark to the tip. They printed the mean height of 58 plants on each of twelve days, up to day 84 [@reed1919]. @fig:f5-16-plants-to-scale shows this mean plant as it grows.

::: figure fig:f5-16-plants-to-scale {fig=f5-16-plants-to-scale width=1 alt="Seven drawings of a sunflower side by side against a scale in centimetres, with a person of 170 centimetres at the left. The heights above the ink mark are 18 centimetres on day 7, 68 on day 21, 131 on day 35, 206 on day 49, 247 on day 63, 254 on day 77 and 254.5 on day 84. The last three plants carry a flower head."}
The mean of 58 sunflowers [@reed1919]. The heights above the ink mark are true to scale. The leaves and heads are drawn from the look of a sunflower, not from the paper.
:::

The plants grow slowly at first, then fast, then slowly again. In the week after day 35 the mean plant grew 38.5 centimetres, and in the last week 0.7. Reed and Holland laid an S-shaped curve over the numbers. You know its kind from Chapter 4, Limits to growth. In the [[logistic-equation]] growth starts in proportion to size and dies out near a limit.

No file, and two authors whom nobody can ask any more. Can you get their curve again?

## Read the parts

They wrote the curve in the way of their time, with a common logarithm. In the letters of this chapter their line is
$$ \log_{10} \frac{h}{H - h} = K \, (t - t_{1/2}). $$ {#eq:f5-16-paper-line}
Here $h$ is the mean height above the mark, and $t$ is the time since the plants were marked. The paper gives three constants. $H = \qty{254.5}{cm}$ is the final height. $t_{1/2} = \qty{34.2}{d}$ is the day on which half of it is reached. $K = \qty{0.0421}{d^{-1}}$ says how steep the curve is.

You want $h$ on the left. Turn the logarithm into a power of ten, $h/(H-h) = 10^{K(t - t_{1/2})}$, and take both sides upside down: $H/h - 1 = 10^{-K(t - t_{1/2})}$. Add 1, and solve for $h$:
$$ h(t) = \frac{H}{1 + 10^{-K (t - t_{1/2})}}. $$ {#eq:f5-16-paper-curve}

Test it before you use it. On day $t_{1/2}$ the power is $10^0 = 1$, and $h = H/2$. Long after that the power is nearly 0, and $h$ comes close to $H$. Both are as they should be.

::: example ex:f5-16-day-seven (The first row by hand)
On day 7 the exponent is $-0.0421 \times (7 - 34.2) = 1.1451$, and $10^{1.1451} = 13.97$. So $h = \qty{254.5}{cm}/(1 + 13.97) = \qty{17.0}{cm}$. The paper prints 17.05. The mean plant measured 17.93.
:::

Do three more rows of @tbl:f5-16-rebuild with your calculator before you look at the third column.

| Day | Measured, cm | Rebuilt, cm | Printed in 1919, cm |
| --- | --- | --- | --- |
| 7 | 17.93 | 17.00 | 17.05 |
| 14 | 36.36 | 31.47 | 31.43 |
| 21 | 67.76 | 55.38 | 55.35 |
| 28 | 98.10 | 90.12 | 90.09 |
| 35 | 131.00 | 132.18 | 132.21 |
| 42 | 169.50 | 173.19 | 173.06 |
| 49 | 205.50 | 205.54 | 205.64 |
| 56 | 228.30 | 227.06 | 227.01 |
| 63 | 247.10 | 239.80 | 239.74 |
| 70 | 250.50 | 246.82 | 246.87 |
| 77 | 253.80 | 250.55 | 250.56 |
| 84 | 254.50 | 252.48 | 252.46 |

: The curve of 1919, run again. The second and the last column are printed in the paper [@reed1919]. The third comes from @eq:f5-16-paper-curve. {#tbl:f5-16-rebuild}

Twelve heights, and the largest difference between the last two columns is 0.13 centimetres. The authors took their values from printed tables, and there the last digits get lost. **The curve of 1919 runs.** All it took was one equation, three constants with their units and a table to compare with.

## How to do it with any paper

@fig:f5-16-rebuild-strip shows the way that you have gone, for any paper.

::: mechanism mech:f5-16-rebuild (From a printed page to the same curve)
1. Read the parts. Mark in the paper each equation, each parameter with its unit, each start value, and the one figure or table that you want to get again.
2. Write them on one sheet of your own. Leave an open space for each thing that you do not find. The spaces are your list of questions.
3. Run the model. Begin with one row by hand, so that you know what a right number looks like.
4. Lay your curve over the printed one. Compare numbers when there are any, not only the shape.
5. If they differ, look for the *first* point where they part. A gap at the start speaks for a wrong start value, a gap that grows for a wrong rate, and a wrong end for a wrong limit.

::: figure fig:f5-16-rebuild-strip {fig=f5-16-rebuild-strip width=1 alt="Five panels. a, a printed page with an equation, a small table and a curve, each ringed. b, a sheet with four lines, of which one is an empty box with a question mark. c, a hand calculator beside the first row of a table. d, a solid curve and a dashed curve drawn over each other that part half-way. e, the same two curves with a ring round the point where they part."}
Rebuilding a model in five steps. The last step saves the most time: it asks where two curves part, and not only whether they do.
:::
:::

## A trap and a slip in a good paper

*The trap.* Suppose that you overlook the small 10 in @eq:f5-16-paper-line and use the natural logarithm. Then you write $\mathrm{e}$ in place of 10, and the dashed curve of @fig:f5-16-log-or-ln comes out. It is an S too, and it passes through the same half-way point. But on day 7 it says 61 centimetres, and the plants had 18.

::: figure fig:f5-16-log-or-ln {fig=f5-16-log-or-ln width=1 alt="Mean height in centimetres from 0 to 280 against days from 0 to 90. Twelve dots rise in an S from 18 on day 7 to 254.5 on day 84. A solid line, named common logarithm, runs close to the dots, a little below them between day 14 and day 28. A dashed line, named natural logarithm, is much flatter: 49 on day 0, 111 on day 28, 227 on day 84. The two lines cross at day 34, at 127 centimetres."}
One equation, read in two ways. The dots are the measured mean heights [@reed1919]. Solid: with the logarithm to the base 10, as the authors meant it. Dashed: with the natural logarithm.
:::

The language of this volume is rates of change, so put the curve into it. Since $10 = \mathrm{e}^{2.303}$, the power $10^{-K(t-t_{1/2})}$ is $\mathrm{e}^{-r(t - t_{1/2})}$ with
$$ r = 2.303 \, K. $$ {#eq:f5-16-natural-rate}
Chapter 4, Limits to growth, shows that this curve is the solution of
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = r \, h \, \Bigl( 1 - \frac{h}{H} \Bigr). $$ {#eq:f5-16-growth-rule}

::: example ex:f5-16-two-constants (Two constants for one growth)
From $K = \qty{0.0421}{d^{-1}}$ follows $r = 2.302585 \, K = \qty{0.0969}{d^{-1}}$. A small plant grows by nearly 10 percent of its height in a day. Who puts 0.0421 for $r$ into the rate gets the dashed curve. So a constant needs one more word beside its unit: in which equation it stands.
:::

*The slip.* The first table of the paper has 169.50 centimetres for day 42, and the second table repeats the value as 169.00. Which one is right? The first table also prints the growth of each week, 38.50 after a height of 131.00, and $131.00 + 38.50 = 169.50$. The authors printed the same fact twice, in two ways, and so you can repair their slip a century later. Remember this trick.

## The same curve, and now look at the plants

You have repeated the model. Is it a good one? Look at the row for day 21. The curve says 55 centimetres and the plants had 68. From day 7 to day 28 all dots lie above the line. Reed and Holland were satisfied with the agreement [@reed1919]. A reader of today, after Chapter 15, Criticism, sees a pattern in what is left over. You can say this only because the model runs.

::: check chk:f5-16-first-difference
You rebuild a model of a growing colony. Your curve begins at the right number, rises too slowly and ends at the right height. Which part of your sheet do you check first?
:::

::: check chk:f5-16-same-letter
A paper on duckweed gives "$K = 0.30$" in an equation with $\log_{10}$. A friend puts $r = 0.30$ per day into $\mathrm{d}N/\mathrm{d}t = rN$. How long does a doubling take in the paper, and how long with your friend?
:::

You could test your work because the authors had printed twelve heights. What if they had printed only the picture?
