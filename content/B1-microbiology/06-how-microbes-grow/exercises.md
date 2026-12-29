---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:b1-06-name-the-part {level=1 kind=context}
Name the part of the growth curve in which each culture is.

1. The number has been the same for a day, and new broth starts the cells again.
2. The number is the same as at the start, and the cells make many ribosomes.
3. The number is eight times as large as an hour and a half ago, and it was eight times smaller again an hour and a half before that.
4. The cloudiness is the same as last week, but only one cell in twenty can still divide.
:::

::: exercise exr:b1-06-five-doublings {level=1 kind=computation}
A culture has 150,000 cells in a millilitre at nine o'clock and 4,800,000 at one o'clock. (Made-up numbers.)

1. How many doublings is that?
2. What is the doubling time in minutes?
3. What is the growth rate for each hour?
:::

::: exercise exr:b1-06-read-the-hills {level=1 kind=data}
Use @fig:b1-06-cold-warm-hot.

1. Which of the four grows at \qty{5}{°C}?
2. Which grow at \qty{45}{°C}?
3. At which temperature between 0 and 125 degrees do none of the four show growth?
4. *Colwellia* is at 100 percent at \qty{14}{°C}, and *E. coli* is at about 8 percent there. Can you say from the figure which of the two doubles faster at \qty{14}{°C}? What else do you need?
:::

::: exercise exr:b1-06-two-runs {level=2 kind=data}
These readings come from two runs of the data set `ecoli-warmth` [@gonzalezsiso2026data]. Each is the median of eight wells, with the blank taken off.

| Run | First time (min) | Optical density | Second time (min) | Optical density |
| --- | --- | --- | --- | --- |
| \qty{31}{°C} | 114.7 | 0.078 | 174.7 | 0.156 |
| \qty{45}{°C} | 29.5 | 0.042 | 84.5 | 0.158 |

1. Calculate both doubling times.
2. After 24 hours the first run stands at 0.737 and the second at 0.325. Which run gave the larger crop, and by which factor?
3. A friend concludes: "Heat makes the cells lazy." Write a better sentence.
:::

::: exercise exr:b1-06-time-that-is-left {level=3 kind=derivation}
A culture starts with few cells and doubles in the time $T_\mathrm{d}$. The food that has been eaten is proportional to the number of cells $N$, as the first cells are too few to count. The food is gone when the number is $N_\mathrm{end}$. At this moment the culture has eaten the part $f$ of the food.

1. Show that the time that is left is $T_\mathrm{d}\,\log_2(1/f)$.
2. Calculate it for $f$ = 1/2, 1/4 and 1/1000 in doubling times.
3. The formula takes the speed as constant to the end. Use @ev:b1-06-old-and-new to say how large the mistake is in a culture of that kind.
:::

::: exercise exr:b1-06-nine-runs {level=3 kind=data}
Take the file `readings.csv` of the data set `ecoli-warmth` from the page of this chapter on the web. It has nine runs with eight wells each.

1. For each run take the median of the eight wells and subtract 0.084, the reading of a well without cells.
2. Find for each run the hour in which the logarithm rises most, and calculate the doubling time from it.
3. Draw the doubling time and the last reading against the logged temperature.
4. The run with the setting 35 has a logged temperature of 37. What do you do with it, and why must you say so in your report?
5. Each run is one plate. Which claims can you make, and for which do you need more plates?
:::
