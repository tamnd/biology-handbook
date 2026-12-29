---
title: Exercises
---

"The law" is @eq:f5-14-rate. Before you compute, say in words what you expect. For a range of 95 percent, keep each value whose $\ln L$ lies at most 1.92 below the top, or whose misfit lies at most $3.84\,\sigma^2$ above the bottom.

::: exercise exr:f5-14-misfit-by-hand {level=1 kind=computation}
A made-up enzyme gives the rates 17, 42 and 58 at the sugar amounts 5, 20 and 60. Student D proposes a top speed of 80 and a half point of 20.

1. Find the three rates of the law and the three gaps.
2. Find the misfit.
3. A second pair has the misfit 14. Which pair do you keep?
:::

::: exercise exr:f5-14-snail {level=1 kind=computation}
A snail crawls along a ruler. After 1, 2 and 3 minutes it stands at 2.1, 3.9 and 6.3 cm (made-up numbers). The model says: distance = speed times time.

1. Find the best speed with the formula of @eq:f5-14-best-top. Here time plays the part of $h$.
2. Find the three gaps. Do they add up to zero?
:::

::: exercise exr:f5-14-read-the-report {level=1 kind=context}
A report says: "The model was fitted to the data and gave $K_\mathrm{M} = 18.32$. The curve passes close to all points, so the mechanism is true." Name three things that are missing, and one sentence that is wrong.
:::

::: exercise exr:f5-14-second-row {level=1 kind=data}
The second row of Student's table holds these counts of yeast cells: 3, 3, 2, 4, 2, 5, 4, 2, 8, 6, 3, 6, 6, 10, 8, 3, 5, 6, 4, 4 [@student1907].

1. Find the most likely average for this row.
2. The border of the range lies about $1.96\sqrt{\mu/n}$ from the best value, for $n$ squares. Find the range. Does it hold the 4.68 of the whole table?
:::

::: exercise exr:f5-14-how-many-squares {level=1 kind=estimation}
You expect about 5 yeast cells in a square and want the average to within 0.1 on each side. Use the border of the last exercise. About how many squares do you need, and how many cells do you count?
:::

::: exercise exr:f5-14-seeds {level=2 kind=derivation}
Of $n$ seeds, $k$ come up. Each seed comes up with the chance $p$, independently of the others. The chance of one given pattern is $p^k(1-p)^{n-k}$.

1. Write $\ln L$ as a function of $p$ and find the $p$ where it is largest.
2. For 14 of 20 seeds, is $p = 0.5$ in the range of 95 percent? And $p = 0.4$?
:::

::: exercise exr:f5-14-second-series {level=2 kind=data}
For experiment 2 of 1913, seven tubes without the thickest, the best top speed and the misfit for some half points are:

| $K_\mathrm{M}$ | 12 | 14 | 15 | 16 | 18 | 20 | 21 | 22 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Best $V_\mathrm{max}$ | 74.6 | 76.6 | 77.6 | 78.5 | 80.2 | 81.8 | 82.6 | 83.4 | 84.8 |
| Misfit | 103.1 | 50.6 | 34.6 | 24.2 | 17.3 | 25.2 | 33.6 | 44.6 | 72.8 |

1. The smallest misfit is 17.2. Find $\sigma^2$.
2. Where does the bar for the range of 95 percent stand? Read the range from the table.
3. The top speed is twice that of experiment 1, and $\sigma$ is nearly three times as large. What does this suggest about errors that are "equally large"?
:::

::: exercise exr:f5-14-five-tubes {level=2 kind=context}
You may measure five tubes of a new enzyme. An older paper puts its half point near \qty{50}{mmol/L}, without a range. Choose five amounts of sugar. Say for each what it is there for. What do you do if the first result says that the half point is 200?
:::

::: exercise exr:f5-14-colonies-back {level=2 kind=computation}
Many colonies start with 20 cells each. After 4 days their mean is 29.8 and their variance is 73. Find $b$ and $d$ per day.
:::

::: exercise exr:f5-14-glow {level=2 kind=derivation}
A cell starts to make a glowing protein at the rate $k$ and loses it at the rate $g$. Their number is $n = (k/g)(1 - e^{-gt})$. You see only the glow $y = c\,n$, and nobody knows the glow $c$ of one molecule.

1. Double $k$ and halve $c$. What happens to $y$ at each time?
2. Which of $c$, $k$, $g$ and $c\,k$ are identifiable from the glow through time?
3. Name one further measurement that would separate the rest.
:::

::: exercise exr:f5-14-culture-logs {level=2 kind=context}
A growing culture is counted three times: 100, 1,000 and 10,000 cells. Each count can be wrong by about 10 percent. Student E fits the exponential curve to the counts by least squares. Student F fits a straight line to their logarithms.

1. How large is a usual gap at each point for student E? Which point decides the fit?
2. Why is F's way better here, although a straight line made things worse for the enzyme?
:::

::: exercise exr:f5-14-one-crane-winter {level=2 kind=data}
At Aransas 183 cranes were counted in the winter of 1998, and 188 in the next, with 17 brown young among them [@cwsfws2005].

1. Find the birds lost, and $b$ and $d$ per head for this step.
2. What would you know about $b$ and $d$ if nobody had written down the colour?
:::

::: exercise exr:f5-14-blocked-gene {level=2 kind=estimation}
A cell holds a steady 500 copies of a protein. You block its making, and after 20 minutes 250 are left. Estimate the rate of loss $g$ and the rate of making $k$ before the block. What did you assume about the block?
:::

::: exercise exr:f5-14-two-tubes {level=3 kind=derivation}
With two tubes, the law runs exactly through both points.

1. Show that $K_\mathrm{M} = (v_2 - v_1)/(v_1/s_1 - v_2/s_2)$.
2. Use the two thinnest tubes, 8.66 at 5.2 and 14.66 at 10.4. Then make the first rate smaller by one usual gap, 0.67. Then also make the second larger by 0.67.
3. When does the formula give no positive answer? What do the two points look like then?
:::

::: exercise exr:f5-14-pool {level=3 kind=derivation}
Three experiments give the half points 17.9, 17.8 and 20.6, with standard errors 1.0, 1.35 and 3.4. Suppose that they are normal and independent and share one true half point $K$. Write the misfit as a sum of squared gaps, each divided by the square of its standard error. Find the $K$ with the smallest misfit and its standard error. Which experiment decides?
:::
