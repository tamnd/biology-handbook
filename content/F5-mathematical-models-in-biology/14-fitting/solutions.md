---
title: Solutions
---

## Are you ready?

::: answer chk:f5-14-ready
1. A state variable changes while the model runs. A parameter is a number that the model holds fixed during a run.
2. $10\,e^{0.2 \times 5} = 27.2$.
3. $20$ at 20 units, and $40 \times 60/80 = 30$ at 60.
4. $1 + 4 + 1 = 6$.
5. The derivative is $1/x$. It is zero at a highest and at a lowest point.
:::

## Check yourself

::: answer chk:f5-14-one-gap
A: $36 \times 41.6/51.6 = 29.02$, and the gap is $26.66 - 29.02 = -2.4$. C: $45 \times 41.6/71.6 = 26.15$, and the gap is $0.5$.
:::

::: answer chk:f5-14-exact-curve
Not a better one. With as many parameters as points a curve can follow each error, and nothing is left over to test it. Ask it to foretell an eighth tube.
:::

::: answer chk:f5-14-best-slope
$\sum vh = 10.5 + 25.6 = 36.1$ and $\sum h^2 = 0.25 + 0.64 = 0.89$, so $V_\mathrm{max} = 40.6$. The gaps are $21 - 20.3 = 0.7$ and $32 - 32.4 = -0.4$.
:::

::: answer chk:f5-14-which-tube-shouts
A small error in a slow tube, which the turning makes large, or an enzyme that does not follow the law at little sugar. Repeat this tube several times, and look at the gap on the plain curve too.
:::

::: answer chk:f5-14-likelihood-ratio
$0.156/0.036 = 4.3$ times. It does not. The four and the two are not the only averages, and the numbers are chances of the data and not of the average.
:::

::: answer chk:f5-14-is-it-in
The misfit rises by $6.70 - 2.26 = 4.44$, more than 1.73, so 15 is outside. $\ln L$ lies $4.44/(2 \times 0.452) = 4.9$ below the top.
:::

::: answer chk:f5-14-half-the-range
The width must fall by a factor of $0.85/0.2 = 4.25$. That takes $4.25^2 = 18$ times the squares, about 1,800.
:::

::: answer chk:f5-14-same-ratio
The first and the second. Both have the ratio 2, and thin tubes show only the ratio. The third has 1.5.
:::

::: answer chk:f5-14-logistic-early
The growth rate $r$ is well fixed, because the early growth is nearly exponential. The room $K$ lies in a valley, because the crowd hardly shows yet.
:::

::: answer chk:f5-14-two-stories
For example (0.1, 0.1) and (0.6, 0.6) per year. Mark the frogs of one year, and count how many marked ones are left in the next.
:::

::: answer chk:f5-14-level-at-rest
Only the ratio $k/g$. Block the making, and watch how fast the level falls: that gives $g$, and then $k$.
:::

::: answer chk:f5-14-second-look
A steady level says only that as much water comes in as goes out. Measure the inflow and the volume: volume divided by inflow is the time. Or put in a harmless dye and see how fast it thins out.
:::

::: answer chk:f5-14-recall
1. Data, a model and a measure of distance.
2. So that gaps up and down do not cancel. Large gaps also cost more.
3. Turning a rate over stretches the errors of the slow tubes, and these stand where they pull most.
4. The data are fixed, and the parameters run.
5. When the errors are independent, normal and equally large.
6. Keep each value whose misfit lies at most $3.84\,\sigma^2$ above the lowest.
7. Many pairs of parameters that fit nearly as well as the best. Measure where their predictions differ most.
8. The number does not matter: it is at rest when $b = d$. An empty population is at rest too.
9. The carrying capacity. The growth is zero.
10. The rule of Poisson. The standard deviation is $\sqrt{4} = 2$.
:::

## Problems

::: solution exr:f5-14-misfit-by-hand
The shares are $5/25 = 0.2$, $20/40 = 0.5$ and $60/80 = 0.75$. Times 80 this gives 16, 40 and 60. The gaps are 1, 2 and −2. The misfit is $1 + 4 + 4 = 9$. It is smaller than 14, so keep D's pair.
:::

::: answer exr:f5-14-misfit-by-hand
Rates 16, 40, 60; gaps 1, 2, −2; misfit 9; keep D's pair.
:::

::: solution exr:f5-14-snail
$\sum vh$ becomes $2.1 \times 1 + 3.9 \times 2 + 6.3 \times 3 = 28.8$, and $\sum h^2$ becomes $1 + 4 + 9 = 14$. The speed is $28.8/14 = 2.057$. The model gives 2.06, 4.11 and 6.17, so the gaps are 0.04, −0.21 and 0.13. They add up to −0.04.
:::

::: answer exr:f5-14-snail
2.06 cm per minute; gaps 0.04, −0.21, 0.13; no, their sum is −0.04.
:::

::: solution exr:f5-14-read-the-report
A reader cannot tell what 18.32 is worth without a range. The unit is missing, and so is the way in which the numbers were found. So are the number of points and what was left out. The last sentence is wrong: other models can pass as close, so a good fit does not show that a mechanism is true.
:::

::: answer exr:f5-14-read-the-report
Three of: range, unit, method, number of points, what was left out. Wrong: "so the mechanism is true".
:::

::: solution exr:f5-14-second-row
The twenty counts add up to 94, so the best average is $94/20 = 4.7$. The border is $1.96\sqrt{4.7/20} = 0.95$ away. The range is 3.75 to 5.65, and 4.68 lies inside.
:::

::: answer exr:f5-14-second-row
4.7; about 3.75 to 5.65; yes.
:::

::: solution exr:f5-14-how-many-squares
Set $1.96\sqrt{5/n} = 0.1$. Then $n = 1.96^2 \times 5/0.1^2 = 1921$. With 5 cells in each that is about 9,600 cells.
:::

::: answer exr:f5-14-how-many-squares
About 1,900 squares and 9,600 cells.
:::

::: solution exr:f5-14-seeds
$\ln L = k\ln p + (n-k)\ln(1-p)$. Its derivative is $k/p - (n-k)/(1-p)$. It is zero when $k(1-p) = (n-k)p$, so $p = k/n = 0.7$. The drop from the top is $14\ln(0.5/0.7) + 6\ln(0.5/0.3) = -4.71 + 3.06 = -1.65$ for 0.5, which is in. For 0.4 it is $14\ln(0.4/0.7) + 6\ln(0.6/0.3) = -7.83 + 4.16 = -3.67$, which is out.
:::

::: answer exr:f5-14-seeds
$p = k/n = 0.7$; 0.5 is in, 0.4 is out.
:::

::: solution exr:f5-14-second-series
$\sigma^2 = 17.2/(7-2) = 3.44$. The bar stands at $17.2 + 3.84 \times 3.44 = 30.4$. The misfit passes it between 15 and 16 and between 20 and 21. The usual gap is $\sqrt{3.44} = 1.9$ against 0.67 in experiment 1. With twice the rate the errors grew by more than a factor of two. So errors here may grow with the rate, and "equally large" is an assumption that needs a test.
:::

::: answer exr:f5-14-second-series
$\sigma^2 = 3.44$; bar at 30.4; range about 15.3 to 20.7; errors seem to grow with the rate.
:::

::: solution exr:f5-14-five-tubes
One good choice is 10, 25, 50, 200 and 500. The two thin tubes fix the ratio, 50 tests the old half point, and the two thick tubes fix the top speed. If the result is 200, the thickest tube had only $500/700 = 71$ percent of the top speed. Then the top speed lies in a valley. Add tubes at 1,000 and 2,000 and fit again.
:::

::: answer exr:f5-14-five-tubes
Some tubes well below 50, one near it, some at many times 50. For 200: add thicker tubes.
:::

::: solution exr:f5-14-colonies-back
$E = 29.8/20 = 1.49$ and $b - d = \ln(1.49)/4 = 0.100$. Then $b + d = 73 \times 0.100/(20 \times 1.49 \times 0.49) = 0.50$. Half of the sum of both lines is $b = 0.30$, and $d = 0.20$.
:::

::: answer exr:f5-14-colonies-back
$b = 0.30$ and $d = 0.20$ per day.
:::

::: solution exr:f5-14-glow
The glow is $y = (ck/g)(1 - e^{-gt})$. Doubling $k$ and halving $c$ leaves $ck$ as it is, so $y$ stays the same at each time. The bend of the curve gives $g$, and its height then gives $ck$. The letters $c$ and $k$ appear nowhere else. A count of the molecules in one cell, or the glow of one molecule, separates them.
:::

::: answer exr:f5-14-glow
Nothing changes. Identifiable: $g$ and $ck$. Not: $c$ and $k$. Measure the glow of a known number of molecules.
:::

::: solution exr:f5-14-culture-logs
The gaps are about 10, 100 and 1,000 cells. Their squares are 100, 10,000 and 1,000,000, so the last point decides for E. A factor of 1.1 adds the same $\ln 1.1 = 0.095$ to each logarithm. So for F the errors are equally large, as least squares assumes. For the rates of the enzyme the errors were equal *before* the turning, and the turning spoiled them.
:::

::: answer exr:f5-14-culture-logs
10, 100, 1,000; the last. The logarithm makes these errors equal; one over the rate makes equal errors unequal.
:::

::: solution exr:f5-14-one-crane-winter
The flock grew by 5 with 17 young, so 12 were lost. Per head $b = 17/183 = 0.093$ and $d = 12/183 = 0.066$. Without the colour you know only $b - d = 5/183 = 0.027$.
:::

::: answer exr:f5-14-one-crane-winter
12 lost; $b = 0.093$, $d = 0.066$; only the difference 0.027.
:::

::: solution exr:f5-14-blocked-gene
After the block $n = 500\,e^{-gt}$. Half is left after 20 minutes, so $g = \ln 2/20 = 0.035$ per minute. At rest $k = g\,n = 0.0347 \times 500 = 17$ copies per minute. This assumes that the block is complete and immediate, and that it does not change the loss.
:::

::: answer exr:f5-14-blocked-gene
$g = 0.035$ per minute, $k$ about 17 per minute; the block acts at once and only on the making.
:::

::: hint exr:f5-14-two-tubes
Write the law as $V_\mathrm{max} = v + K_\mathrm{M}\,v/s$, once for each tube, and set the two right sides equal.
:::

::: answer exr:f5-14-two-tubes
1. $v_1 + K_\mathrm{M}v_1/s_1 = v_2 + K_\mathrm{M}v_2/s_2$ gives the formula.
2. The half point is 23.5, then 53, then 117.
3. When $v_1/s_1 \le v_2/s_2$. Then the rate grows at least in proportion to the sugar, and the points show no bend.
:::

::: hint exr:f5-14-pool
Set the derivative of $\sum (K_i - K)^2/e_i^2$ to zero, with $e_i$ for the standard error. The sum of the weights $1/e_i^2$ then gives $1/e^2$ for the result.
:::

::: answer exr:f5-14-pool
$K = \sum (K_i/e_i^2)\big/\sum (1/e_i^2) = 18.0$. The weights are 1, 0.55 and 0.09, so $e = 1/\sqrt{1.64} = 0.78$. Experiment 1 decides, and experiment 4 hardly counts.
:::
