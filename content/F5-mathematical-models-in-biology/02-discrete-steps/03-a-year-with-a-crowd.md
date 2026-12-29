---
title: A year with a crowd
---

A pair of whooping cranes on the winter marsh does not share its place. It holds a territory and drives other cranes out. In a study of the 1980s it measured 117 hectares on average, and the territories became smaller as the flock grew [@cwsfws2005]. The marsh does not grow. At some number of cranes the next pair finds no room.

A meadow is an easier case. Think of a plant that lives for one year: it comes up from seed, flowers, sheds its seeds and dies. This meadow and its numbers are made up. When the plants stand far apart, each leaves 1.5 plants for the next year on average. When 1,000 plants stand there, light and water are enough for each to be replaced by exactly one.

## What one more neighbour costs

Look at the growth per head: the change in one step, divided by the number of plants. On the empty meadow it is $\lambda - 1$, here $0.5$. At 1,000 plants it is 0. The assumption is a straight line between them: each further plant lowers the growth per head by the same amount. Panel (a) of @fig:f5-02-crowding shows it.

Now fill a table. The share of the room that is still free is $1 - N/1000$. The new plants are $0.5$ times the plants times the free share.

| Year | Plants now | Free share of the room | Plants added | Plants next year | With no crowd |
| --- | --- | --- | --- | --- | --- |
| 0 | 100 | 0.900 | 45 | 145 | 150 |
| 1 | 145 | 0.855 | 62 | 207 | 225 |
| 2 | 207 | 0.793 | 82 | 289 | 338 |
| 3 | 289 | 0.711 | 103 | 392 | 506 |

In the second line there are 145 plants, so the free share is $1 - 0.145 = 0.855$. The plants added are $0.5 \times 145 \times 0.855 = 62$. Next year there are $145 + 62 = 207$. The last column is the rule of @sec:the-same-factor-each-year with $\lambda = 1.5$. After four steps the crowd has cost more than a hundred plants.

With letters, $K$ is the number at which crowding stops growth. The plants added are $(\lambda - 1) N_t (1 - N_t/K)$, and the rule is

$$ N_{t+1} = N_t + (\lambda - 1)\, N_t \left(1 - \frac{N_t}{K}\right). $$ {#eq:f5-02-crowding}

::: figure fig:f5-02-crowding {fig=f5-02-crowding width=1 alt="Panel a: a straight line of the growth per head against the number of plants falls from 0.5 at no plants through zero at 1,000 plants, marked K. Panel b: plants next year against plants this year. A curve starts at zero, runs above a thin dashed diagonal and meets it at 1,000."}
The crowd for $\lambda = 1.5$ and $K = 1000$. (a) The assumption: growth per head falls in a straight line. (b) The rule that follows from it. Where the curve is above the dashed diagonal, next year has more plants.
:::

::: model mod:f5-02-crowding (A year with a crowd) {lean="none: a set of assumptions about a population, with no statement to prove"}
*Assumptions.* One generation in a step. All plants are alike, and so are all years. No seed comes in or leaves. The growth per head falls in a straight line, from $\lambda - 1$ on an empty meadow to 0 at $K$.

*The rule.* Next year's number follows from @eq:f5-02-crowding.

*Where it fails.* The straight line goes below $-1$ when $N$ is large, and then the rule gives a number below zero. This happens above $\lambda K / (\lambda - 1)$. For the meadow that is 3,000 plants.
:::

## What the rule says

- **Few plants.** If $N$ is small beside $K$, then $N/K$ is near 0 and the bracket is near 1. The rule becomes $N_{t+1} = N_t + (\lambda - 1) N_t = \lambda N_t$, the old rule.
- **A full meadow.** If $N = K$, the bracket is 0, nothing is added, and next year has $K$ plants again.
- **Too many plants.** If $N$ is above $K$, the bracket is below 0, and next year has fewer.

Ecology calls $K$ the [[carrying-capacity>]]. In this rule it is the number at which the young replace the dead exactly. It comes from births and deaths under the conditions of one place, and it moves when the conditions move.

The straight line is only the shortest way to say "a crowd costs growth". Another form is named after the fishery scientist William Ricker [@ricker1954]. There each further animal multiplies the growth by the same factor below 1:

$$ N_{t+1} = N_t\, \lambda^{1 - N_t/K}. $$ {#eq:f5-02-ricker}

For few plants the rule is $\lambda N_t$ again, and at $K$ the number stays. It never falls below zero. From 100 plants with $\lambda = 1.5$ it gives 144, 204, 282 and 377, a little behind the 145, 207, 289 and 392 of the table. Two different stories can give nearly the same row of numbers.

::: check chk:f5-02-next-crowded-year
Continue the table by one line: start from 392 plants in year 4. Give the free share, the plants added and the plants of year 5.
:::

::: check chk:f5-02-read-the-diagonal
In panel (b) of @fig:f5-02-crowding, what does a point on the dashed diagonal mean? What happens to the number of plants at a place where the curve runs below it?
:::
