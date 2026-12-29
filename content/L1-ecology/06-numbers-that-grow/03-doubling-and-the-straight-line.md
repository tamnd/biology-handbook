---
title: Doubling and the straight line
---

Sit beside the cup on the windowsill for one whole day. There is no moment at which "the gain of the day" arrives. A daughter breaks off here at nine and there at a quarter past two. In a pond with a million fronds new ones appear all the time, and the number climbs like water that runs into a bath.

For such smooth growth we ask how fast the number rises at this moment: so many fronds more per day, as the plants stand now. We write this speed as $\mathrm{d}N/\mathrm{d}t$, where $t$ is the time. Read it as one word, "the speed of $N$". The rule that we found in the cup then says: the speed is the rate per head times the number of heads.

::: model mod:l1-06-constant-rate (Growth at a constant rate per head) {lean="none: a model of life science; its solution is a standard fact of calculus"}
Each individual adds to the population at the same rate per head $r$, at every moment and at every density:
$$ \frac{\mathrm{d}N}{\mathrm{d}t} = r N. $$ {#eq:l1-06-speed}
If there are $N_0$ individuals at time 0, then after the time $t$ there are
$$ N(t) = N_0\, e^{r t}. $$ {#eq:l1-06-exp}
The model leaves out crowding, seasons, age, luck and the two side doors.
:::

This is [[exponential-growth>]], the growth that Volume F1 drew for bacteria. Volume F5 shows how the second formula follows from the first. Here a table shows what the letter $e$ does.

## From steps to a smooth climb

Take 10 fronds with a rate of 0.262 per day. First pretend that all new fronds of a day come at its end. Then the count after a day is $10 \times 1.262 = 12.6$. Next let half of them come at noon. At noon there are $10 \times 1.131$ fronds, and in the afternoon all of these grow, so the day ends with $10 \times 1.131 \times 1.131 = 12.8$. Make the steps smaller, and each step works on what the last one left.

| Steps in one day | Growth factor of one step | Factor of the day | Fronds after a day |
| --- | --- | --- | --- |
| 1 | 1.262 | 1.262 | 12.6 |
| 2 | 1.131 | 1.279 | 12.8 |
| 4 | 1.0655 | 1.289 | 12.9 |
| 24 | 1.0109 | 1.298 | 13.0 |
| smooth | | $e^{0.262} = 1.300$ | 13.0 |

The factors creep up and stop at 1.300. That limit is what $e^{r t}$ gives for one day. So our cup of the first section, which grew by the factor 1.30 a day, has a rate of 0.262 per day at each moment. The gain of a whole day, 0.30, is a little larger, because it also counts the daughters of daughters born on the same day. From now on $r$ is the rate at each moment. When $r$ is small, as for the cranes, the two values hardly differ.

::: example ex:l1-06-rate-from-two-counts (A rate from two counts)
Two counts and the time between them give $r$. From @eq:l1-06-exp, $e^{r t} = N/N_0$, so $r$ is the natural logarithm of the ratio, divided by the time. The cup went from 10 to 62 fronds in 7 days. The ratio is 6.2, and $\ln 6.2 = 1.82$. So $r = \frac{1.82}{\qty{7}{d}} = \qty{0.26}{d^{-1}}$.

Now the cranes: from 15 in the winter of 1941 to 220 in that of 2005 is a ratio of 14.7 in 64 years, and $\ln 14.7 = 2.69$. So $r = \frac{2.69}{\qty{64}{a}} = \qty{0.042}{a^{-1}}$, where a stands for a year.

A check at the edge: if the two counts are equal, the ratio is 1, its logarithm is 0, and $r$ is 0.
:::

## The doubling time

How long does it take until the number has doubled? The ratio is then 2, and $\ln 2 = 0.69$. So the [[doubling-time>]] is

$$ t_\mathrm{d} = \frac{\ln 2}{r} \approx \frac{0.69}{r}. $$ {#eq:l1-06-doubling}

The number $N_0$ has dropped out. Ten fronds need as long to become twenty as ten million need to become twenty million. For the cup, 0.69 divided by 0.262 per day gives 2.6 days. For the cranes, 0.69 divided by 0.042 per year gives between 16 and 17 years.

Now you can answer the first question of your prediction. The mat covers the pond on day 30 and doubles every three days, so go backwards and halve. On day 27 it covered one half, on day 24 one quarter, on day 21 one eighth. Six halvings back, on day 12, it was 1/64. A hundredth lies a little before that, on day 10. For a third of the month the mat was smaller than a hundredth of the pond. "It covers only a few percent" sounds like plenty of time, and it is four or five doublings away from everything.

## A straight line on the right axis

@fig:l1-06-crane-log draws the crane counts twice. On an ordinary axis, equal steps mean equal additions. The early winters lie squeezed at the bottom, and the curve seems to wake up about 1980.

Panel (b) has the same dots on an axis on which equal steps mean equal factors. From 10 to 20 is as far as from 100 to 200. On such an axis, growth at a constant rate is a straight line, because each year multiplies by the same factor and so climbs by the same step. The slope of the line is the rate.

::: figure fig:l1-06-crane-log {fig=l1-06-crane-log width=1 alt="Two graphs of the number of cranes against the winter from 1938 to 2024. Panel a, an ordinary axis from 0 to 800: the dots lie near the bottom until about 1970 and then climb to 220 in 2005; eight rings with upright bars from 2015 to 2024 lie between 460 and 560. Panel b, an axis with equal steps for 10, 100 and 1,000: the same dots scatter around a straight line that rises from about 16 to above 200 in 2005, and its dashed part goes on to about 450 in 2024. The rings lie on or above the dashed part."}
The crane flock on two axes. Dots are peak winter counts of 1938 to 2005 [@prrip2007]. Rings are estimates from flights over the main area in eight winters from 2015 on, with intervals of 95 percent [@butler2025]. The line in (b) is fitted to the logarithms of the dots only. Its dashed part goes beyond them.
:::

::: example ex:l1-06-read-the-crane-line (Reading the line)
*Axes.* The winter lies along the bottom. The upright axis of panel (b) multiplies: 10, 20, 50, 100.

*Line.* It is the straight line that lies closest to the logarithms of the 68 counts. Its slope is 0.039 per year, so the doubling time is $0.69/0.039 = 17.7$ years. From two counts we got 0.042. The line uses all the counts, so no single odd winter carries it.

*Pattern.* The dots lie above the line for some years and then below it, in slow waves. The recovery plan noted ups and downs about ten years apart and gives no sure cause [@cwsusfws2005].

*Doubt.* The early bend of panel (a) was the work of the axis. Nothing new began in 1980. The flock grew by about 4 percent a year before and after.
:::

This also answers the second question. A typical year brought about 4 percent. That is less than one bird a year when the flock had 15 birds, and about nine when it had 220.

How much does the straight line prove? It says that a constant rate describes the counts well over these years. It does not say why the rate was what it was, and we saw in @sec:the-ledger-of-a-crane-flock that births and deaths both changed beneath the same slope. What would show that the model is wrong? Dots that bend away from the line in one direction and stay away. Growth that slows down makes such a bend, and it must come at some time.

::: check chk:l1-06-equal-factors
On the axis of panel (b), the step from 20 to 40 cranes has some height. Which other step has the same height: 40 to 60, 40 to 80, or 100 to 120?
:::

::: check chk:l1-06-doubling-of-a-city
A population has $r = 0.02$ per year. How long does it take to double? How long to become eight times as large?
:::

::: check chk:l1-06-same-line-two-stories
Two populations both have $r = 0.04$ per year for thirty years. In one of them births and deaths per head are ten times as high as in the other. Can you tell them apart from the straight line? What would you count?
:::
