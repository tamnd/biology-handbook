---
title: From a step to a rate
---

Water hyacinth (*Pontederia crassipes*) floats on ponds and slow canals all over the warm world, with round, shiny leaves and pale purple flowers. A side shoot runs over the water, grows leaves and roots of its own, and is a new plant. One review gives seven days for the time in which a patch doubles when the water is rich and warm [@harun2021]. Imagine that you row past a patch of 100 plants.

Chapter 2 would choose a step, say a week, and write a rule that takes you from one visit to the next. That suits a beetle with one brood in a year. But one shoot takes root on Tuesday morning, another in the night to Thursday. The week is a property of your notebook and not of the patch. What happens when the step gets smaller?

## The same patch with smaller steps

A [[doubling-time]] of seven days goes with a growth rate of $\ln 2$ over seven days, as Volume F1 showed: 0.693 over 7 days, about 0.1 per day. In words: each plant makes, on average, a tenth of a new plant in each day.

Now make a rule with a step. In two days each plant makes $0.1 \times 2 = 0.2$ new plants, so each step multiplies the patch by 1.2. Fill in the row yourself for ten days:

| Day | 0 | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| New plants in the step before | | 20 | 24 | 28.8 | 34.6 | 41.5 |
| Plants | 100 | 120 | 144 | 172.8 | 207.4 | 248.8 |

The rule makes a small mistake in each step. The plants that appear on the first morning make no shoots until the next step begins. So a shorter step should give a few more plants, and it does.

| Step in days | Steps in ten days | Each step multiplies by | Plants after ten days |
|---|---|---|---|
| 10 | 1 | 2 | 200 |
| 5 | 2 | 1.5 | 225 |
| 2 | 5 | 1.2 | 248.8 |
| 1 | 10 | 1.1 | 259.4 |
| 0.01 | 1,000 | 1.001 | 271.7 |

Look down the last column. The numbers settle as the steps shrink, and more digits show that they settle at 271.8. This answer does not depend on your notebook, and @fig:f5-03-step-to-rate shows how the stairs close in on it.

::: figure fig:f5-03-step-to-rate {fig=f5-03-step-to-rate width=1 alt="Two graphs of plants against days, from 100 plants at day 0. Panel a: three lines of straight pieces end at day 10 at 200 with one step, at 225 with two steps and at 259 with ten steps. The smooth curve above them ends at 272. Panel b: the smooth curve with three straight lines from its point at day 0. The line to day 10 has the slope 17.2, the line to day 5 has 13.0, and the line that touches the curve has 10."}
From a step to a rate, for a patch of 100 plants that grows by 0.1 per day for each plant. (a) Smaller steps come closer to one smooth curve. (b) When the second day moves toward the first, the mean slope settles at 10 plants per day, the slope of the curve at that point.
:::

## The rate at a moment

What is left when the step has shrunk? The plants that a step adds go to zero, and so does the time of the step. But the first divided by the second settles at a definite value, the rate at that moment. The dial of a motorbike shows such a rate: 40 km/h now.

*A recall of calculus.* The mean rate between two moments is the change divided by the time, $\Delta N / \Delta t$. In a graph it is the slope of the straight line through two points of the curve. Move the second point toward the first. If the slope settles at one value, this value is the derivative, written $dN/dt$. Its unit is the unit of $N$ over the unit of $t$, here plants per day. Two facts are used in this chapter: the derivative of $e^{at}$ is $a\,e^{at}$, and the derivative of $\ln x$ is $1/x$ for positive $x$.

For the smooth curve the mean rate over ten days is 17.2 plants per day. Over five days it is 13.0, over one day 10.5 and over a tenth of a day 10.05. At the first moment it is 10 plants per day, 0.1 per day for each of the 100 plants.

::: derivation der:f5-03-step-to-rate (From the rule with a step to the rate) {lean="none: the step from a rule with steps to an equation is a choice of model, and the limit is the definition of the derivative"}
Call the number of plants $N$, the growth rate for each plant $r$ and the length of the step $\Delta t$. The plants at the end of a step are the plants at its start and the new ones:
$$ N(t + \Delta t) = N(t) + r\,N(t)\,\Delta t. $$
Take $N(t)$ to the other side and divide by $\Delta t$. The left side is now the mean rate over the step:
$$ \frac{N(t + \Delta t) - N(t)}{\Delta t} = r\,N(t). $$
Let the step go to zero. The left side goes to the derivative, and the right side stays as it is:
$$ \frac{dN}{dt} = r\,N. $$ {#eq:f5-03-growth}
:::

Read @eq:f5-03-growth aloud: *at each moment the patch gains plants at the rate of $r$ for each plant that is there.* The curve that obeys it is $N = N_0 e^{rt}$, with $N_0$ plants at the start. Its derivative is $r$ times $N$ itself. This is [[exponential-growth>]], now written as a law for each moment. After ten days it gives $100 \times e^{1} = 271.8$, where our table settled.

## When a rate is the right word

A mayfly that flies for a few days in one season is best described with a step of a year. For a plant that buds at any hour or for yeast in dough, use a rate.

The equation leaves things out. It speaks of 271.8 plants, and no pond holds 0.8 of a plant: the smooth number stands for a count that is large. Chapter 12, Small numbers, treats the patch with three plants. The equation also takes $r$ as fixed. If you count each week and find that the growth for each plant goes down as the pond fills, the equation is wrong for that pond. Chapter 4, Limits to growth, repairs it.

::: check chk:f5-03-rate-now
The rate of the patch is 10 plants per day at noon today. A friend says: "So there will be 10 new plants at noon tomorrow." What is wrong, and is the true number of the model larger or smaller?
:::
