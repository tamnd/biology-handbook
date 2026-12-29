---
title: Yeast in a flask
---

Shortly before 1913 a researcher named T. Carlson put a little baker's yeast (*Saccharomyces cerevisiae*) into wort, the sweet liquid from which beer is made. Each hour Carlson took a sample, spun it in a centrifuge and read how much yeast packed together at the bottom [@carlson1913]. Raymond Pearl printed the numbers again in 1925, with a smooth curve through the dots [@pearl1925], and teachers still use them today.

Here are ten of the nineteen readings, in the units of Pearl's table:

| Hour | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|
| Yeast | 9.6 | 29.0 | 71.1 | 174.6 | 350.7 | 513.3 | 594.8 | 640.8 | 655.9 | 661.8 |

Pearl's table calls the steps days. Other prints of the same numbers say hours, and only hours fit what is known of yeast, which doubles here in about 1.3 of them. We did not see the first print of 1913 and read the steps as hours.

## Ask the data the right question

The amount rises to about 660 and stays there. Any rule with a ceiling can do that. The logistic equation says more, and the extra part is what we should test. Divide @eq:f5-04-logistic by $N$:

$$ \frac{1}{N}\,\frac{dN}{dt} = r - \frac{r}{K}\,N. $$ {#eq:f5-04-per-head}

The left side is the growth *for each unit of yeast*, the change per hour as a share of what is there. The right side is a straight line in $N$. It starts at $r$ when $N$ is small, and it reaches zero at $N = K$. So the test needs no curve in time. Plot the growth for each unit against the amount, and look whether the dots lie on a falling line.

You can do it by hand. In the hour from 5 to 6 the yeast went from 119.1 to 174.6. The change is 55.5. The mean amount in the hour is 146.9. So each unit gained $55.5 / 146.9 = 0.38$ per hour. Fill in the last column:

| Hours | From | To | Change | Mean amount | For each unit, per hour |
|---|---|---|---|---|---|
| 1 to 2 | 18.3 | 29.0 | 10.7 | 23.7 | 0.45 |
| 5 to 6 | 119.1 | 174.6 | 55.5 | 146.9 | 0.38 |
| 8 to 9 | 350.7 | 441.0 | 90.3 | 395.9 | 0.23 |
| 12 to 13 | 594.8 | 629.4 | 34.6 | 612.1 | 0.06 |

::: evidence ev:f5-04-yeast-line (Does growth for each unit of yeast fall in a straight line?)
*Question.* Is the growth of each unit of yeast lower when there is more yeast in the flask, and is the fall a straight line?

*Method.* Take the nineteen hourly readings of Carlson [@carlson1913], as Pearl printed them [@pearl1925]. For each of the 18 hours divide the change by the mean amount, and plot the result against the mean amount.

*Control.* If crowding made no difference, the dots would lie on a level line.

*Result.* The dots fall from 0.62 per hour in the first hour to 0.003 in the last. The straight line of least squares starts at 0.53 per hour and reaches zero at 666 units. The dots of the first five hours scatter widely about it, between 0.40 and 0.62. The later ones lie close.

*Rules out.* A constant growth rate, and so growth without a limit.

*Open.* This is one flask. The readings do not say what holds the yeast back: food, room or its own waste. And a slightly bent line would fit as well.
:::

Keep the graph of @fig:f5-04-yeast-per-head in mind, for you can make it from any two columns of time and number. The two ends of the line are the two numbers of the model, its [[model-parameter|parameters]]. We use $r = 0.53$ per hour and $K = 665$ units from here on.

::: figure fig:f5-04-yeast-per-head {fig=f5-04-yeast-per-head width=0.95 alt="A graph with 18 dots. The horizontal axis is the mean amount of yeast in the hour, from 0 to 700. The vertical axis is growth for each unit of yeast per hour, from 0 to 0.7. The dots begin between 0.40 and 0.62 at small amounts and fall towards the lower right, with 0.38 at 216, 0.23 at 396 and close to zero from 640 on. A straight line falls from 0.53 at zero to zero at 666. Its two ends are marked r and K."}
Growth for each unit of yeast against the amount of yeast, for each hour of Carlson's culture. The line is fitted to the dots. Where it meets the vertical axis you read $r$, and where it meets the level of no growth you read $K$.
:::

## Why the first dots scatter

The dots on the left lie far from the line. One is 0.10 above it, another 0.08 below. At the start there is little to measure. An error of one unit in the reading of 18.3 moves the dots beside it by about 0.05. The same error near 600 moves them by less than 0.002. So the dots that tell you $r$ are the worst ones, and those that tell you $K$ are the best. Chapter 14, Fitting, shows how to give each dot the weight that it deserves.

::: check chk:f5-04-per-head
In the hour from 9 to 10 the yeast goes from 441.0 to 513.3. Work out the growth for each unit, and compare it with the line at that amount.
:::

::: check chk:f5-04-other-shapes
Draw by hand how the graph would look (a) for yeast without any limit, and (b) for yeast that grows at full speed until the food is gone and then stops at once.
:::
