---
title: Exercises
---

"The crowded rule" is @eq:f5-02-crowding. Before you compute, say in words what the next number should do: rise, fall or stay.

::: exercise exr:f5-02-crane-books {level=1 kind=computation}
In the winter of 2002 the flock of Aransas had 185 cranes. In the next winter there were 169 adults and 25 young.

1. How many birds were lost, and what was the new count?
2. Find $b$, $d$ and $\lambda$ for this step.
:::

::: exercise exr:f5-02-geometric-by-hand {level=1 kind=computation}
An island starts with 50 geese, and each year the number is multiplied by 1.2. (The numbers are made up.)

1. Fill in the counts of the next four years.
2. In which year is the number first more than twice the start?
:::

::: exercise exr:f5-02-mean-factor {level=1 kind=data}
The first four counts of the cranes, for the winters 1938 to 1941, were 18, 22, 26 and 16.

1. Find the factor of each of the three steps.
2. Take the ordinary mean of the three factors. Does it say that the flock grew or shrank?
3. Find the factor that, used three times, leads from 18 to 16. Which of the two numbers tells the truth about the flock?
:::

::: exercise exr:f5-02-read-the-web {level=1 kind=context}
A friend shows you four cobwebs without numbers: (a) a staircase that leads to the crossing, (b) a spiral that opens, (c) a spiral that closes, (d) a closed box. For each one describe the row of counts, and say what you know about the slope at the crossing.
:::

::: exercise exr:f5-02-too-many {level=1 kind=computation}
The meadow has $\lambda = 1.5$ and $K = 1000$. After a year of heavy sowing 1,400 plants stand on it. Use the crowded rule for three years. Does the number ever fall below 1,000 on this walk?
:::

::: exercise exr:f5-02-hidden-assumptions {level=2 kind=context}
A town has 40 pairs of storks. An official writes: "They had 1.1 times as many pairs as the year before, so in 25 years we shall have over 400 pairs."

1. Check the arithmetic.
2. Name three assumptions in the sentence.
3. Which one would you check first, and with which count?
:::

::: exercise exr:f5-02-colony-with-guests {level=2 kind=derivation}
In a colony of birds a share $a$ of the birds comes back each year, with $0 < a < 1$, and $c$ new birds arrive: $N_{t+1} = a N_t + c$.

1. Find the fixed point $N^*$.
2. Show that the gap $N_t - N^*$ is multiplied by exactly $a$ in each step, from any start.
3. For $a = 0.8$ and $c = 30$, after how many years is a gap of 100 birds below 10?
:::

::: exercise exr:f5-02-largest-gain {level=2 kind=derivation}
In the crowded rule the plants added in one step are $(\lambda - 1) N (1 - N/K)$. Use the derivative to find the $N$ at which most plants are added, and the number added there. Check it for the meadow, $\lambda = 1.5$ and $K = 1000$.
:::

::: exercise exr:f5-02-harvest {level=2 kind=derivation}
Each year, after the new plants have come up, a gardener takes 80 plants from the meadow with $\lambda = 1.5$ and $K = 1000$.

1. Write the new rule and find its two fixed points.
2. Find the slope at each. Which one is stable?
3. What happens to a meadow that starts with 150 plants? What if the gardener takes 130 each year?
:::

::: exercise exr:f5-02-ricker-slope {level=2 kind=derivation}
For the rule of Ricker, $f(N) = N \lambda^{1 - N/K}$, the slope at $K$ is $1 - \ln \lambda$. Show this. For which $\lambda$ is the full meadow stable? Compare with the crowded rule. (The derivative of $\lambda^{1 - N/K}$ is $-\frac{\ln \lambda}{K} \lambda^{1 - N/K}$.)
:::

::: exercise exr:f5-02-doubling-cranes {level=2 kind=data}
In the winter of 1985 there were 97 cranes, and in the winter of 2003 there were 194.

1. Find the mean factor of one year over these 18 years, without a logarithm of 97 or 194.
2. Forecast the winter of 2025 with it. Compare with the survey: 540, interval from 483 to 609.
3. Give one reason in the cranes and one in the counting why the forecast can miss.
:::

::: exercise exr:f5-02-forecast-years {level=2 kind=estimation}
With $\lambda = 3.9$ a small error grows on average by a factor of about 1.6 each year. You call a forecast useless when it is off by 100 plants.

1. Estimate for how many years a forecast is useful if the count is wrong by 1 plant.
2. How many more years do you win if the error is only 0.01 plants, in a mean over many meadows?
3. For $\lambda = 1.5$ the error near $K$ is halved each year. What does better counting win there?
:::

::: exercise exr:f5-02-test-the-cycle {level=2 kind=context}
A field of an annual plant shows many, few, many, few for eight years. One person says: the crowd does it. Another says: the rain comes every second year.

1. What does each idea foretell for a plot from which you remove half of the seedlings in a year of many?
2. Plan the test with plots: how many, how chosen, what is the control, what do you count, and for how long?
3. Which result would refute the idea of the crowd?
:::

::: exercise exr:f5-02-two-year-values {level=3 kind=derivation}
Measure the crowded rule in the units $x = \frac{(\lambda - 1) N}{\lambda K}$.

1. Show that the rule becomes $x_{t+1} = \lambda x_t (1 - x_t)$, the form of May.
2. A cycle of two years has $p = \lambda q (1 - q)$ and $q = \lambda p (1 - p)$ with $p \neq q$. Show that $p + q = \frac{\lambda + 1}{\lambda}$ and $p q = \frac{\lambda + 1}{\lambda^2}$.
3. For which $\lambda$ do two such real numbers exist? Find them for $\lambda = 3.3$, and turn them back into plants with $K = 1000$.
:::

::: exercise exr:f5-02-draw-the-route {level=3 kind=computation}
Use a spreadsheet. For $\lambda = 2.6, 2.7, 2.8$ and so on up to $4.0$, run the crowded rule for 200 years from 100 plants with $K = 1000$, and plot the last 50 numbers of each run above its $\lambda$.

1. Describe the picture from left to right.
2. Make the steps finer between 3.4 and 3.6. Where do you see four values first?
:::
