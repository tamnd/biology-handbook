---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For every growth, state the doubling time and its condition, and ask of each answer: how many doublings is that, and does the time feel too long because the mind counts by adding?

::: exercise exr:f1-12-doublings-rule {level=1 kind=context}
After $n$ doublings a starting number is multiplied by $2^n$.

1. By what factor is a number multiplied after 10 doublings, to the nearest round power of ten?
2. By what factor after 30 doublings?
3. One cell doubles every 20 minutes. How many cells after 2 hours?
:::

::: exercise exr:f1-12-day-count {level=1 kind=computation}
*E. coli* doubles every 20 minutes in rich food.

1. How many doublings in one hour?
2. How many doublings in one day?
3. By what factor does the number grow in one day, as a round power of ten?
:::

::: exercise exr:f1-12-true-false {level=1 kind=context}
For each statement, say whether it is true or false, and correct the false ones in one line.

1. A gap of forty powers of ten takes thousands of doublings to cross.
2. Exponential growth goes on without limit.
3. A population that doubles every 40 years is growing exponentially.
4. Starting a doubling sum from a million cells instead of one roughly halves the time to the finish.
:::

::: exercise exr:f1-12-ten-blocks {level=1 kind=computation}
Use the fact that $2^{10} \approx 10^3$.

1. About what power of ten is $2^{20}$?
2. About what power of ten is $2^{40}$?
3. About how many doublings give a factor of $10^{12}$?
:::

::: exercise exr:f1-12-earth-mass {level=2 kind=computation}
One bacterium has a mass of about \qty{1e-15}{kg}. The Earth has a mass of about \qty{6e24}{kg}.

1. By what factor is the Earth heavier than one bacterium?
2. How many doublings does it take to cross that factor?
3. At a 20-minute doubling time, how long is that in hours and in days?
:::

::: exercise exr:f1-12-flask {level=2 kind=computation}
A full *E. coli* culture holds about \qty{1e9}{} cells in each millilitre.

1. How many cells fill a one-litre flask?
2. Starting from one cell, how many doublings to fill the flask?
3. How long is that at 20 minutes a doubling, and how far short of the 132 doublings to the Earth is it?
:::

::: exercise exr:f1-12-td-to-r {level=2 kind=computation}
The doubling time and the growth rate are linked by $t_d = \ln 2 / r$, with $\ln 2 \approx 0.69$.

1. Find the growth rate of *E. coli* with a doubling time of \qty{20}{min}, in per hour.
2. Find the growth rate of a human cell culture with a doubling time of one day, in per day.
3. A culture has a growth rate of \qty{0.5}{h^{-1}}. What is its doubling time?
:::

::: exercise exr:f1-12-r-to-td {level=2 kind=computation}
A bacterium grows with a rate of \qty{1.4}{h^{-1}} in one food and \qty{0.35}{h^{-1}} in another.

1. Find the doubling time in each food.
2. By what factor is the first food faster?
3. In one line, say what the condition tells you that the rate by itself does not.
:::

::: exercise exr:f1-12-pond {level=2 kind=context}
A weed doubles its cover on a pond each day and covers the whole pond on day 30.

1. On what day was the pond half covered?
2. On what day a quarter covered?
3. For about how many of the 30 days did the pond look less than a tenth covered?
:::

::: exercise exr:f1-12-head-start {level=2 kind=computation}
The Earth sum takes 132 doublings from a single cell.

1. How many doublings does a head start of 1000 cells save?
2. How many does a head start of a million cells save?
3. In one line, say why even a huge head start changes the finishing time so little.
:::

::: exercise exr:f1-12-smooth {level=2 kind=computation}
Smooth exponential growth is $N(t) = N_0 \, e^{r t}$.

1. A culture starts at \qty{1e6}{} cells with a rate of \qty{2}{h^{-1}}. How many cells after 3 hours?
2. Check your answer against counting in doublings: how many doublings is 3 hours at this rate, and what factor is that?
3. Do the two answers agree to one figure?
:::

::: exercise exr:f1-12-coin {level=2 kind=estimation}
A coin is doubled in value each day, starting at one penny on day 1.

1. What is it worth on day 10?
2. What is it worth on day 30?
3. In one line, say why the last few days add far more than all the days before.
:::

::: exercise exr:f1-12-radius {level=3 kind=estimation}
A clump of cells grows as a solid ball while it doubles its mass every 20 minutes. One cell is about \qty{1}{\micro m} across.

1. The volume grows with the number of cells. By what factor does the radius of the ball grow for each doubling of the mass?
2. Chapter 8 showed that diffusion feeds only a thin outer shell of such a ball. In one or two sentences, say why the inside of a large clump starves even while food sits at the edge, and link this to the limits of @sec:why-it-never-happens.
3. Estimate the radius after 40 doublings, and compare it with the thickness, about \qty{100}{\micro m}, that diffusion can feed.
:::

::: exercise exr:f1-12-doubling-time {level=3 kind=data}
Carry out @lab:f1-12-doubling-time and report your work.

1. Give your daily or hourly counts for two jars, and plot each on a logarithmic axis.
2. Read the doubling time off the straight part of each curve, and state it as an honest range from the two jars.
3. Mark the day the curve begins to bend, and state the final count. What does the bend show, and what is the final count called?
:::

::: exercise exr:f1-12-world {level=3 kind=estimation}
The number of people on Earth was about 1 billion in 1800 and about 8 billion in 2023.

1. By what factor did it grow over those years?
2. About how many doublings is that, and what average doubling time does it give over the period?
3. In one or two sentences, say why this doubling cannot go on, and name the limit from @sec:why-it-never-happens that applies to people.
:::
