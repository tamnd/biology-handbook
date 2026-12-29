---
title: Exercises
---

A pocket calculator is enough. Where numbers are made up, the text says so.

::: exercise exr:f5-04-fill-the-table {level=1 kind=computation}
A bowl has room for 80 water fleas. Each flea makes 0.5 new ones per day when there is no crowding (made-up numbers). You begin with 8 fleas and use the rule of the free share with steps of one day.

1. Make a table for days 0 to 3 with fleas, free share, new fleas per flea and new fleas in the day.
2. How many would there be on day 3 with no limit?
:::

::: exercise exr:f5-04-units-of-rules {level=1 kind=derivation}
Two friends propose other rules for crowding, with $N$ and $K$ as counts and $r$ per day. Rule (a) is $dN/dt = r N - N^2$, and rule (b) is $dN/dt = r N (K - N)$.

1. In which of the two do the units not agree?
2. In rule (b), what is the growth for each individual when $N$ is small? Which unit must the constant $r$ have, so that this comes out per day?
:::

::: exercise exr:f5-04-pond-riddle {level=1 kind=estimation}
In the riddle the patch doubles each day and fills the pond on day 30.

1. Which share of the pond is covered on day 25, and on day 20?
2. The pond has 1,000 square metres, and a frond covers about 10 square millimetres. How many fronds fill it?
3. With how many fronds did the riddle begin on day 0? Is the start believable?
4. Say in one sentence what the logistic equation changes about the last week.
:::

::: exercise exr:f5-04-yeast-hours {level=1 kind=computation}
Use @eq:f5-04-solution with $r = 0.53$ per hour, $K = 665$ and $N_0 = 9.6$.

1. Find the amount of yeast at hour 5 and at hour 10.
2. The readings were 119.1 and 513.3. By how many percent does the model miss each?
:::

::: exercise exr:f5-04-carlson-table {level=2 kind=data}
Carlson's readings from hour 7 to hour 12 are 257.3, 350.7, 441.0, 513.3, 559.7 and 594.8 units.

1. For each of the five hours find the change, the mean amount and the growth for each unit.
2. Draw the five points and a straight line by eye. Read $r$ and $K$.
3. Your $r$ differs from 0.53 per hour. Which readings of the full table would you need to find $r$ better, and why?
:::

::: exercise exr:f5-04-ten-to-ninety {level=2 kind=derivation}
1. Show that the time from 10 percent to 90 percent of $K$ is $2 \ln 9 / r$. (Use $q$.)
2. Find this time for the yeast, and for duckweed with $r = 0.4$ per day.
3. Neither $K$ nor $N_0$ is in the formula. Say in words what this means for two dishes of different size.
:::

::: exercise exr:f5-04-shade {level=2 kind=derivation}
In a dish $b_0 = 0.45$, $d_0 = 0.05$ per day, $b_1 = 0.002$ and $d_1 = 0$ (made-up numbers).

1. Find $r$ and $K$. How many fronds bud and how many die per day at the ceiling?
2. A second dish has $b_0 = 0.45$, $d_0 = 0.05$, $b_1 = 0$ and $d_1 = 0.002$. Show that both dishes follow the same curve.
3. What would you count to tell the two dishes apart at the ceiling?
:::

::: exercise exr:f5-04-harvest {level=2 kind=derivation}
Each day you skim off the share $h$ of the fronds on a pond. The rule is now $dN/dt = r N (1 - N/K) - h N$, with $h$ smaller than $r$.

1. At which number, above zero, does the pond rest?
2. How many fronds do you take per day at that number?
3. For which $h$ is this the most, and how much is it?
4. What happens when $h$ is larger than $r$?
:::

::: exercise exr:f5-04-too-many {level=2 kind=computation}
You tip 300 fronds into the dish with $r = 0.4$ per day and $K = 200$.

1. Find $q_0$. What does its sign mean?
2. How many fronds are there after 1, 2 and 5 days?
3. When have half of the 100 surplus fronds gone?
:::

::: exercise exr:f5-04-verhulst-points {level=2 kind=computation}
Verhulst found the ceiling from three counts at equal distances in time. For the solution of the logistic equation it is
$$ K = \frac{N_1\,(N_0 N_1 + N_1 N_2 - 2 N_0 N_2)}{N_1^2 - N_0 N_2}. $$

1. The counts for Belgium in 1815, 1830 and 1845 are 3.627, 4.247 and 4.801 million. Find $K$.
2. Now let the last count be 4.849 million, one percent more. Find $K$ again.
3. What do you learn about the ceiling?
:::

::: exercise exr:f5-04-census-table {level=2 kind=data}
The table gives the people of the United States (48 states and the capital) and the curve of 1920, in millions.

| Year | 1910 | 1930 | 1950 | 1970 | 1990 | 2010 |
| --- | --- | --- | --- | --- | --- | --- |
| Census | 92.0 | 122.8 | 150.7 | 202.1 | 247.1 | 306.7 |
| Curve | 92.0 | 122.4 | 148.7 | 167.9 | 180.4 | 187.9 |

1. By how many percent does the census differ from the curve in each year?
2. In which twenty years did the country gain most, by the curve and by the census?
3. A reader of 1950 says: "The law of growth is proved." Write an answer of two sentences.
:::

::: exercise exr:f5-04-room-food-waste {level=2 kind=context}
A crowded cup of duckweed has stopped growing. Three stories compete: the plants shade each other, the water has run out of salts, or the plants have put something harmful into the water.

1. For each story name one thing that you can do to the cup and that makes growth start again if the story is right.
2. Which of your three tests cannot tell two of the stories apart? Repair it.
3. What is the control?
:::

::: exercise exr:f5-04-followers {level=1 kind=context}
A news page writes: "The number of users of the new app follows the law of growth exactly. The curve fits with an error of one percent. It will stop at 80 million." The graph shows a line that bends up all the way. Use the three questions of @sec:forecasts-that-failed. What do you believe, and what not?
:::

::: exercise exr:f5-04-gompertz-top {level=3 kind=derivation}
For the rule of Gompertz, $dN/dt = k N \ln (K/N)$:

1. Find the number at which the population grows fastest.
2. Find the speed there, and compare the place with the one of the logistic equation.
3. What does the growth for each individual do when $N$ goes to zero? Why is this a weak point of the rule for small populations?
:::

::: exercise exr:f5-04-symmetry {level=3 kind=derivation}
Show that the logistic curve is symmetric about its middle: the amount above $K/2$ at the time $s$ after $t_{1/2}$ equals the amount below $K/2$ at the time $s$ before it. Then test it on Carlson's readings, with the middle at hour 8. Which pairs of hours do you compare, and what should each pair add up to?
:::
