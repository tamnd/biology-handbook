---
title: Chance steps of a count
---

Count the messages of one gene in one yeast cell. There are four. For half a minute nothing happens. Then there are five. A minute later there are four again. You see waiting, and then a step.

Volume F1 told you two facts about such a small count: its spread is about the square root of its mean, and some cells hold none. This section builds the rule behind them.

## From flow to chance

Chapter 3, Rates of change, described something that is made at a steady rate and lost in proportion to how much there is:

$$ \frac{dn}{dt} = k - g\,n . $$ {#eq:f5-12-smooth}

Here $n$ is the number now, $k$ is the number made in one unit of time, and $g$ is the rate of loss for each one. The number comes to rest where making and losing are equal, at $n = k/g$. A [[rate-equation]] like this one lets $n$ take any value, 3.7 as well as 4.

Now let $n$ be a count. With $k = 0.4$ in one minute the gene does not make 0.4 of a message in a minute, but it makes about 40 in 100 minutes. So we read $k$ as a chance: in a short time $dt$ a message is made with chance $k\,dt$. In 0.1 minutes the chance is 0.04.

The loss works in the same way. Each message has a chance $g\,dt$ to be broken up in the time $dt$. With $g = 0.1$ in one minute, a message lives for 10 minutes on average. Any of the $n$ messages can be the next to go, so the chance that one of them goes is $g\,n\,dt$. @fig:f5-12-box-of-chances shows both ways to draw it.

::: figure fig:f5-12-box-of-chances {fig=f5-12-box-of-chances width=0.95 alt="Panel a, a flow: a box, the number of messages, with an arrow in marked k and an arrow out marked g n. Panel b, chance steps: five circles with the numbers 2 to 6. Arrows up are marked k d t. Arrows back are marked 3 g d t to 6 g d t."}
The same process drawn twice. (a) As a flow: a box with one arrow in and one arrow out. (b) As chances: the count hops between whole numbers. Only the chance of a hop down grows with the count.
:::

::: model mod:f5-12-birth-and-death (Making and losing by chance) {lean="none: a list of assumptions about a count, not a statement of mathematics"}
*Assumptions.* A count $n$ is a whole number, 0 or more. In a short time $dt$ it goes up by one with chance $k\,dt$, and down by one with chance $g\,n\,dt$. Two steps never fall into the same short time. Only the count that is there now sets the chances. The numbers $k$ and $g$ stay the same.

*What it leaves out.* The cell does not grow or divide. The gene does not rest and wake up, and a message does not grow old.

*What would show it wrong.* Messages that come in bunches.
:::

Each step in a cell has causes. We leave them out and keep how often the step happens.

## A table by hand

Take $k = 0.4$ and $g = 0.1$ in one minute, and a short time of $dt = 0.1$ minutes. Work out the first two rows yourself.

| Messages now | Chance of a step up | Chance of a step down | Chance that nothing happens |
| --- | --- | --- | --- |
| 0 | 0.04 | 0 | 0.96 |
| 2 | 0.04 | 0.02 | 0.94 |
| 4 | 0.04 | 0.04 | 0.92 |
| 8 | 0.04 | 0.08 | 0.88 |

With 0 messages nothing can be lost, so the count never goes below zero. With 4 messages, the level at rest $k/g$, a step up and a step down are equally likely. With 8 messages a step down is twice as likely as a step up. No force pulls the count to 4. Above 4 it goes down more often than up, and that is all.

At the level at rest the smooth equation says that nothing changes. In the model with chance the count at 4 still has a chance of 0.08 to move in each 0.1 minutes.

::: definition def:f5-12-demographic-stochasticity (Demographic stochasticity) {lean="none: a term of biology, not a statement of mathematics"}
**Demographic stochasticity** is the change of a number by the luck of single births and deaths, when each individual has the same chances and meets the same conditions. They can be animals, cells or molecules.
:::

For molecules people often say "intrinsic noise", the own part in @sec:two-colours-in-one-cell. A dry year that hits all animals at once is something else.

## What the mean does

Do the chances still give the old equation? Take a crowd of cells, all with the same $k$ and $g$, and ask for the mean count over the crowd. Write $\langle n \rangle$ for this mean.

::: derivation der:f5-12-mean (The mean over many cells obeys the smooth equation) {lean="none: a mean over many cells, written out here"}
In the short time $dt$, the expected change of a cell with $n$ messages is each step times its chance, $(+1)\,k\,dt + (-1)\,g\,n\,dt = (k - g\,n)\,dt$. Now take the mean over all cells of the crowd. The number $k$ is the same for each cell, and the mean of $g\,n$ is $g$ times the mean of $n$. So the mean changes by $(k - g\,\langle n \rangle)\,dt$. Divide by $dt$:

$$ \frac{d\langle n \rangle}{dt} = k - g\,\langle n \rangle . $$ {#eq:f5-12-mean}
:::

This is @eq:f5-12-smooth with the mean in the place of the number. So the smooth equation is not wrong. It speaks about the mean of many cells, and no single cell needs to follow it.

::: pitfall
This works because the loss is a straight line in $n$. For a loss such as $g\,n^2$ it fails, because the mean of a square is not the square of the mean.
:::

::: check chk:f5-12-chance-of-a-minute
A gene has $k = 0.4$ in one minute. A friend says that the chance to make a message in 5 minutes is $0.4 \times 5 = 2$. What went wrong?
:::

::: check chk:f5-12-at-rest-but-moving
A single cell has reached the level at rest, and it holds 4 messages. Will it hold 4 messages in an hour? What does "at rest" mean in the model with chance?
:::
