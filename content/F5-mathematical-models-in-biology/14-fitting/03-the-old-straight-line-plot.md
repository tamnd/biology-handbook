---
title: The old straight-line plot
---

A ruler, a pencil and paper with small squares: these were the tools of a laboratory in 1934. A ruler cannot draw a curve that levels off, and nobody wanted to try nine half points by hand. So Hans Lineweaver and Dean Burk turned the law upside down, and it became a straight line [@lineweaver1934].

## Turning the law over

Take one divided by both sides of @eq:f5-14-rate, and split the fraction:

$$ \frac{1}{v} = \frac{K_\mathrm{M} + s}{V_\mathrm{max}\,s} = \frac{1}{V_\mathrm{max}} + \frac{K_\mathrm{M}}{V_\mathrm{max}}\cdot\frac{1}{s}. $$ {#eq:f5-14-upside-down}

Plot $1/v$ against $1/s$. The law says that the points lie on a line. It meets the upright axis at $1/V_\mathrm{max}$, and its slope is $K_\mathrm{M}/V_\mathrm{max}$. Lay the ruler, read two numbers, and you are done.

For perfect data the line and the curve give the same two numbers. But data have errors, and an error does not survive the turning unchanged.

::: example ex:f5-14-stretched-error (The same error, turned over)
Suppose each rate can be wrong by 0.67 millidegrees per minute, the usual gap of @ex:f5-14-average-gap.

*The fastest tube.* The rate is 36.36, and $1/36.36 = 0.0275$. If it was read too low by 0.67, it becomes $1/35.69 = 0.0280$. The point moves by 0.0005.

*The slowest tube.* The rate is 8.66, and $1/8.66 = 0.1155$. If it was read too low by 0.67, it becomes $1/7.99 = 0.1252$. The point moves by 0.0097.

The same error at the bench moves the slowest point about 19 times as far as the fastest.
:::

A small step of size $e$ in $v$ moves $1/v$ by about $e/v^2$, because the derivative of $1/v$ is $-1/v^2$. The slowest tube is slower by a factor of 4.2, and $4.2^2 = 18$. This agrees with the example.

And where does this shaky point stand? It has the least sugar, so it has the largest $1/s$. It sits at the far right, away from all others, where a point pulls hardest at a line. The plot gives the loudest voice to the worst witness.

## What it does to the numbers

For the seven tubes as they are, the line gives $V_\mathrm{max} = 39.5$ and $K_\mathrm{M} = 18.4$. The curve gave 39.1 and 17.9. That is close, but it was luck. Change the slowest rate by one usual gap, 0.67, down or up. The curve moves its half point to 18.3 or 17.5. The line moves to 21.2 or 16.1. Panel (a) of @fig:f5-14-straight-line shows how one point swings the whole line.

Now let a computer repeat the experiment 10,000 times. In each made-up experiment the true numbers are 39.1 and 17.9, and each rate gets a random error with a [[standard-deviation>]] of 0.67. Then both methods must find the half point again.

| Method | Middle 95 percent of the 10,000 half points |
| --- | --- |
| least squares on the curve | 16.0 to 19.9 |
| straight line through the turned points | 14.0 to 24.0 |

::: figure fig:f5-14-straight-line {fig=f5-14-straight-line width=1 alt="Panel a: one over the rate against one over the sugar. Six dots lie on a line and crowd at the left; the last stands far at the right with an open circle above and one below it. Two dashed lines lead to the open circles and part from the full line. Panel b: two humps of the half points from 10,000 made-up experiments. The hump for the curve is high and narrow, from 16 to 20. The hump for the line is low and wide, from 14 to 24."}
(a) The seven tubes turned over. Open circles: the slowest rate, wrong by one usual gap down or up. Dashed: the lines that follow. (b) Half points from 10,000 made-up experiments with a true value of 17.9, marked below the axis. Data from [@michaelis1913], experiments from our own program.
:::

The middle of both heaps lies near 17.9, so neither method is biased by much. But the line is two and a half times as unsure, from the same work at the bench.

The fault is not that the line is straight. Least squares treats all gaps as equally serious. That was fair for the rates, and after the turning it is no longer fair. You can repair it: give each turned point the weight $v^4$, and the line comes back near the curve. But then you need a computer, and with a computer you can fit the curve.

*Fit the numbers that you measured, with the errors that they have.* If you turn, square or take the logarithm of data, you also change the errors. Sometimes this helps: errors in proportion to the size of a count become equal in its logarithm.

## Two ways to fit

::: lab lab:f5-14-fit-1913 (Two fits for the tubes of 1913) {kind=data data=michaelis-menten-1913 hazard=0 minutes=60 people=none}
*Question.* The paper has another series, experiment 4, with about as much enzyme as our seven tubes. Do both ways of fitting find the same enzyme in it?

*Your prediction.* The half point should be the same. Write down which method will come nearer to 17.9, and how far off you expect the other to be.

*Safety.* You work with numbers on paper. A pocket calculator is enough, and a spreadsheet is faster.

*Your data.* These are the rows of experiment 4 in `extract/rates.csv`, in the data folder [@michaelis1913]:

| Sugar, mmol/L | 24 | 48 | 96 | 193 | 385 | 770 |
| --- | --- | --- | --- | --- | --- | --- |
| Rate, millidegrees per minute | 20.7 | 28.4 | 34.5 | 37.4 | 36.5 | 29.7 |

*First, a decision.* The thickest tube is slower than the two before it, and the law can never fall. So this tube shows something that the law leaves out. Decide *before* you fit whether you use it, and write down why.

*Steps.*

1. *The curve.* Take $K_\mathrm{M} = 10$. Work out $h$ for each tube, then the best top speed with @eq:f5-14-best-top, then the misfit.
2. Repeat with 15, 20, 25 and 30. Draw the misfit against $K_\mathrm{M}$ and read the lowest point.
3. *The line.* Work out $1/s$ and $1/v$ for each tube. Draw the points and lay a line through them, with a ruler or with the formula of Volume F4.
4. Read $V_\mathrm{max}$ and $K_\mathrm{M}$ from the height at zero and the slope.
5. Do both once more with the other decision about the thickest tube.

*What could be wrong.* Each tube was run once, so the table does not show how much a repeat would differ. The rates are slopes that were drawn by hand.

*After the lab.* Keep your sheet: you need the misfits in @sec:how-sure-of-a-fitted-number.
:::

Do it before you read on.

::: remark rem:f5-14-three-series (What we find)
We left out the thickest tube of experiments 2 and 4. All numbers are from our own program.

| Experiment | Curve: $V_\mathrm{max}$ | Curve: $K_\mathrm{M}$ | Line: $V_\mathrm{max}$ | Line: $K_\mathrm{M}$ |
| --- | --- | --- | --- | --- |
| 1, seven tubes | 39.1 | 17.9 | 39.5 | 18.4 |
| 2, seven tubes, twice the enzyme | 80.1 | 17.8 | 76.2 | 15.0 |
| 4, five tubes | 40.3 | 20.6 | 41.3 | 23.2 |

Twice the enzyme gives twice the top speed, and the half point stays. The curve finds half points from 17.8 to 20.6. The line finds them from 15.0 to 23.2, for one and the same enzyme.

With the thickest tube of experiment 4 in the table, the curve falls to $K_\mathrm{M} = 14.0$, and its misfit jumps from 6.8 to 63. The jump is the warning.
:::

::: check chk:f5-14-which-tube-shouts
You plot $1/v$ against $1/s$ and one point lies far off the line, at the far right. Give two explanations, and say how you would find out which one is right.
:::
