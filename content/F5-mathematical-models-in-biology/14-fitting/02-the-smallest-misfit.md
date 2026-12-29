---
title: The smallest misfit
---

Imagine a hiker in fog who wants the lowest point of a valley. The hiker cannot see it, but each step tells whether the ground goes up or down. A fit works like that. The place on the map is the pair of parameters, and the height is the misfit.

A search by hand on a whole map gets long. For this law you can get rid of one of the two parameters, with one line of calculus.

## First the top speed

Hold $K_\mathrm{M}$ fixed for a moment, at 20. Then each tube has a fixed share of the top speed,

$$ h = \frac{s}{K_\mathrm{M} + s}, $$ {#eq:f5-14-share}

and the model says $v = V_\mathrm{max} h$. This is a straight line through zero. Only its slope is unknown.

::: derivation der:f5-14-best-top-speed (The best top speed for a given half point) {lean="none: one derivative of a parabola, done in full in the text"}
The misfit is the sum over the tubes of $(v - V_\mathrm{max} h)^2$. Written out, each term is $v^2 - 2 V_\mathrm{max} v h + V_\mathrm{max}^2 h^2$. As a function of $V_\mathrm{max}$, the sum is a parabola that opens upwards, so it has one lowest point, where its derivative is zero.

The derivative of one term is $-2vh + 2V_\mathrm{max}h^2$. Write $\sum$ for "add over all tubes". At the lowest point

$$ -2\sum v h + 2V_\mathrm{max}\sum h^2 = 0, \qquad\text{so}\qquad V_\mathrm{max} = \frac{\sum v h}{\sum h^2}. $$ {#eq:f5-14-best-top}

*Units.* The share $h$ has none, so the right side has the unit of $v$. *A test.* If the data lie on the curve exactly, $v = V h$, then the right side is $V\sum h^2/\sum h^2 = V$.
:::

Fill the table for $K_\mathrm{M} = 20$:

| $s$ | $v$ | $h$ | $vh$ | $h^2$ |
| --- | --- | --- | --- | --- |
| 5.2 | 8.66 | 0.206 | 1.79 | 0.043 |
| 10.4 | 14.66 | 0.342 | 5.02 | 0.117 |
| 20.8 | 21.14 | 0.510 | 10.78 | 0.260 |
| 41.6 | 26.66 | 0.675 | 18.00 | 0.456 |
| 83.3 | 32.36 | 0.806 | 26.09 | 0.650 |
| 167 | 36.36 | 0.893 | 32.47 | 0.798 |
| 333 | 36.36 | 0.943 | 34.30 | 0.890 |
| **Sum** | | | **128.45** | **3.214** |

The best top speed for this half point is $128.45/3.214 = 39.97$. Student B guessed 40, and that was a good guess. The misfit is 4.10.

## Then the half point

Now only one number is left. Do the same for a few values of $K_\mathrm{M}$, and write down the misfit each time.

| $K_\mathrm{M}$ tried | 10 | 15 | 16 | 17 | 18 | 19 | 20 | 25 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Best $V_\mathrm{max}$ | 35.2 | 37.8 | 38.3 | 38.7 | 39.2 | 39.6 | 40.0 | 41.8 | 43.5 |
| Misfit | 47.7 | 6.7 | 4.1 | 2.6 | 2.3 | 2.8 | 4.1 | 19.2 | 43.0 |

The misfit falls, turns and climbs again. The lowest point lies near 18. A finer search gives $K_\mathrm{M} = 17.9$ and $V_\mathrm{max} = 39.1$, with the misfit 2.26 (@fig:f5-14-misfit-curve).

::: figure fig:f5-14-misfit-curve {fig=f5-14-misfit-curve width=1 alt="Panel a: the misfit against the half point from 5 to 35. Nine dots lie on a curve that falls steeply from 47.7 at 10, touches its lowest point 2.26 at 17.9, and climbs slowly to 43 at 30. Panel b: seven dots of rate against sugar and the best curve through them, with a thin dashed line at the top speed 39.1 and a dotted line down from the curve at 17.9."}
(a) The misfit for each half point, with the best top speed for each. (b) The curve at the lowest point: top speed 39.1, half point 17.9. Data from [@michaelis1913], fit by our own short program.
:::

A half point of 10 is out of the question, and so is 30. But 17 and 19 are nearly as good as 18. Keep this in mind: the *bottom* of the curve gives the best number, and its *width* says how much the data care.

::: example ex:f5-14-average-gap (How large is a usual gap?)
The misfit 2.26 belongs to seven tubes. The fit has used two parameters to come near them, so divide by $7 - 2 = 5$ and not by 7:

<!-- bhb:allow U003 the numbers stand without their unit -->
$$ \sigma^2 = \frac{2.26}{5} = 0.452, \qquad \sigma = \sqrt{0.452} = 0.672 . $$

A usual gap is 0.67 millidegrees per minute. That is about 2 percent of the fastest rates and 8 percent of the slowest.
:::

Why divide by 5? With two free parameters the curve could run through two of the points with no gap at all. So two of the seven gaps are used up, and five are left to show the errors.

::: remark rem:f5-14-program (What the program does)
A spreadsheet or a statistics program does this search for any curve. It starts from your guess and walks downhill, and it can stop in the wrong hollow. So start it from several guesses, and draw the curve over the data before you believe a number.
:::

## What the best number is not

The result 17.9 belongs to three things together: the enzyme, the seven tubes and the law. It is the least bad number for this law, and it does not say that the law is true. Other tubes would give another number. In the next section we fit a second series with twice the enzyme. Should $V_\mathrm{max}$ stay the same? Should $K_\mathrm{M}$?

::: check chk:f5-14-best-slope
Two tubes only: $h = 0.5$ with the rate 21, and $h = 0.8$ with the rate 32. Use @eq:f5-14-best-top to find the best $V_\mathrm{max}$. Then find the two gaps.
:::
