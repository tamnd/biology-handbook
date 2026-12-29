---
title: A curve or a straight line?
---

You have the table of 1913, a pencil and a ruler. You want $V_\mathrm{max}$ and $K_\mathrm{M}$. The curve gives neither at a glance: the points climb towards a ceiling that they never touch, and a ruler does not follow a curve.

In 1934 Hans Lineweaver and Dean Burk showed a way to use the ruler [@lineweaver1934]. Take the law and turn both sides upside down:

$$ \frac{1}{v} = \frac{1}{V_\mathrm{max}} + \frac{K_\mathrm{M}}{V_\mathrm{max}}\cdot\frac{1}{[\text{S}]}. $$ {#eq:m1-11-reciprocal}

Plot $1/v$ against $1/[\text{S}]$, and the law becomes a straight line. It meets the upright axis at $1/V_\mathrm{max}$, and its slope is $K_\mathrm{M}/V_\mathrm{max}$. For decades this was the usual way. The algebra is right. The trouble comes with the errors of measurement.

## What the reciprocal does to an error

::: example ex:m1-11-stretched-error (The same error, twice)
Say that each rate of the second experiment can be wrong by 0.002 degrees in a minute, up or down.

*A fast flask.* The rate is 0.0750. Its reciprocal is 13.3. With the error it lies between $1/0.077 = 13.0$ and $1/0.073 = 13.7$. The point can move by 0.7.

*The slowest flask.* The rate is 0.0267. Its reciprocal is 37.5. With the error it lies between $1/0.0287 = 34.8$ and $1/0.0247 = 40.5$. The point can move by 5.7.

The error was the same. In the new plot it is $5.7/0.7 = 8$ times as large for the slow flask.
:::

And in the new plot the slow flasks lie far out to the right, while the fast ones crowd together near the axis (@fig:m1-11-straight-lines). So the point with the largest error has the strongest pull on the line.

::: figure fig:m1-11-straight-lines {fig=m1-11-straight-lines width=1 alt="Two plots of the same seven rates. Left, rate against sucrose: seven points with error bars of equal length, spread along a curve that levels off. Right, one divided by the rate against one divided by the sucrose: the same points on a straight line. Four crowd at the left with tiny bars, and the last, far at the right, has a long one."}
The same seven flasks, drawn twice. Each bar shows an error of 0.002 degrees in a minute. In the plot of the rates (left) the bars are equally long. In the plot of the reciprocals (right) the bar of the slowest flask is about eight times as long as that of the fastest. Data from Michaelis and Menten [@michaelis1913].
:::

A computer needs no ruler. It can try pairs of $V_\mathrm{max}$ and $K_\mathrm{M}$ on the *rates as they were measured*, and take the pair with the smallest sum of squared distances between points and curve. That is the method of [[least-squares>|least squares]], here for a curve.

## Do it yourself

::: lab lab:m1-11-table-of-1913 (Fit the table of 1913) {kind=data data=michaelis-menten-1913 hazard=0 minutes=60 people=none}
*Question.* Which $V_\mathrm{max}$ and $K_\mathrm{M}$ describe the second experiment of Michaelis and Menten? How much do they change with the method?

*Your prediction.* Read the half point from the table at the start of @sec:speed-levels-off, by eye. Write it down.

*First, a decision.* The flask with \qty{770}{mmol/L} runs slower than the one with 385. The law cannot do that, whatever its constants are. The authors blame the solution, which holds 264 grams of sugar in a litre. So decide *before you fit* whether the law was meant for this flask, and write down why. If you decide after the fit, you will be tempted to choose the answer that you like.

*Work.*

1. Open `extract/rates.csv` in the data folder. Take the rows of experiment 2. Leave out the row with \qty{0.77}{mol/L} for now.
2. In a spreadsheet, set two cells for $V_\mathrm{max}$ and $K_\mathrm{M}$, and begin with 0.08 and 15.
3. Add a column for the rate that the law gives, and one for the squared difference to the measured rate. Sum them.
4. Change the two cells until the sum is as small as you can make it, by hand or with the solver of the program. This is the direct fit.
5. Now add columns for $1/[\text{S}]$ and $1/v$, and let the program draw the straight line. Work out $V_\mathrm{max}$ and $K_\mathrm{M}$ from its height at zero and its slope.
6. Put the row with \qty{0.77}{mol/L} back in, and do both again.

*What could be wrong.* The first rates were drawn by eye. Each flask was run once, so the table does not show how much a repeat would differ.

*Next.* Do the same with experiment 1, which has half the enzyme.
:::

Do it before you read on.

## What we find

Seven flasks, direct fit: $V_\mathrm{max}$ = 0.0801 ± 0.0015 degrees in a minute and $K_\mathrm{M}$ = 17.8 ± \qty{1.3}{mmol/L}. The numbers after the sign are [[standard-error>|standard errors]]. The curve misses the points by 0.002 or so, with no pattern. Michaelis and Menten had 16.7 from a drawing on paper with a logarithmic scale.

The straight line through the reciprocals gives 0.0762 and 15.0 from the same seven flasks. Its $K_\mathrm{M}$ is more than two standard errors away from the direct fit. The slowest flask was a little faster than the curve, and it pulled the line down.

With the eighth flask the direct fit gives 0.0745 and 14.4. The curve then runs too low through the good points at 96 to 385 and too high at 770. A fit always gives you two numbers. Whether they mean something, you see only when you look at the points beside the curve.

## Which method is nearer to the truth?

One table cannot tell, because nobody knows the true $K_\mathrm{M}$ of that flask. So turn the question round. Take a true curve with $K_\mathrm{M}$ = 16.7 and $V_\mathrm{max}$ = 0.078, add small random errors to the seven flasks, and fit. Do this 4,000 times. We did it on a computer, with errors of 0.003 degrees in a minute. The middle nine tenths of the answers lay here:

| Method | $K_\mathrm{M}$ in mmol/L |
| --- | --- |
| direct fit of the curve | 13.5 to 20.5 |
| straight line, $1/v$ against $1/[\text{S}]$ | 11.8 to 25.0 |

The straight line is not wrong on the average flask. It is nearly twice as uncertain, from the same work at the bench. Two other straight-line plots stretch the errors less. Sencer Buzrul tried all three on twelve published tables, beside the direct fit. The direct fit did best, and the reciprocal line was in no table the nearest to it [@buzrul2026].

So draw the straight line if you like. It is a good way to *show* data, and Chapter 14, Blocking an enzyme, uses it for that. Take your numbers from the curve.

::: check chk:m1-11-read-line
A straight line through the reciprocals meets the upright axis at 0.02 and has the slope 0.06. The units are minutes per degree, and substrate in mmol/L. Find $V_\mathrm{max}$ and $K_\mathrm{M}$.
:::

::: check chk:m1-11-crowded-points
You can measure five flasks. A friend proposes 100, 200, 300, 400 and 500 mmol/L of sucrose for an enzyme with a $K_\mathrm{M}$ near 18. What is wrong with the plan, and what do you propose?
:::
