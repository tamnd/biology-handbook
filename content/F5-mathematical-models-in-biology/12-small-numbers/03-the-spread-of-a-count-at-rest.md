---
title: The spread of a count at rest
---

Saumil Gandhi and co-workers counted single messages in cells of baker's yeast, *Saccharomyces cerevisiae*. Short pieces of DNA with a glowing dye stuck to one kind of message, and each message became a bright dot. For the gene *PRP8* they found 2.5 messages in a cell on average [@gandhi2011].

If the model of the last section holds, how should such counts be spread? We look for $p(n)$, the chance to find $n$ messages in a cell. It is also the share of cells with $n$ messages in a large crowd.

## Up and down must balance

Picture the crowd on a staircase. On step 0 stand the cells with no message, on step 1 those with one, and so on. After a while the numbers on the steps no longer change, although each cell still hops.

Now watch the edge between step 2 and step 3. If more cells crossed it upwards than downwards, the crowd above would grow. At rest it does not grow, so the hops up from 2 are as frequent as the hops down from 3: $k\,p(2) = 3g\,p(3)$. The same holds at every edge. Between step $n-1$ and step $n$ we have

$$ k\,p(n-1) = g\,n\,p(n) . $$ {#eq:f5-12-balance}

Write $m = k/g$ for the level at rest of the smooth equation, and divide by $g\,n$. This gives a rule to go from each step to the next:

$$ p(n) = \frac{m}{n}\,p(n-1) . $$ {#eq:f5-12-staircase}

## A hill made by hand

Take $m = 2$. Give step 0 the height 1 and mend that at the end. Each new height is the one before it, times $2/n$.

| Step | Multiply by | Height | Share of cells |
| --- | --- | --- | --- |
| 0 | | 1 | 0.135 |
| 1 | 2/1 | 2 | 0.271 |
| 2 | 2/2 | 2 | 0.271 |
| 3 | 2/3 | 1.333 | 0.180 |
| 4 | 2/4 | 0.667 | 0.090 |
| 5 | 2/5 | 0.267 | 0.036 |
| 6 | 2/6 | 0.089 | 0.012 |

The heights add up to 7.39 when you go on. All shares together must make 1, so divide each height by 7.39. The heights go up while $n$ is smaller than $m$ and go down when $n$ is larger. That makes a hill.

The number 7.39 is $e^2$, with $e = 2.718$. Calculus knows this sum: $1 + m + m^2/2 + m^3/6 + \dots = e^m$.

::: law law:f5-12-poisson (The Poisson distribution of a count at rest) {evidence=xp:f5-12-yeast-counts lean="none: the balance at each edge is derived in the text; the theorem is in Volume P1 of Math 3.0"}
In the model of making and losing by chance (@mod:f5-12-birth-and-death), the count at rest is $n$ with the chance
$$ p(n) = \frac{m^n}{n!}\,e^{-m}, \qquad m = \frac{k}{g}. $$ {#eq:f5-12-poisson}
Here $n!$ is $1 \times 2 \times 3 \times \dots \times n$, and $0! = 1$. The mean and the variance of the count are both $m$.
:::

Volume P1 of Math 3.0 treats the Poisson distribution in full. Set $n = 0$, and you have the second fact of Volume F1: a share $e^{-m}$ of the cells holds none.

## Why the variance equals the mean

The mean is $m$, because the crowd obeys @eq:f5-12-mean, which comes to rest at $k/g$. The variance follows from the staircase rule.

::: derivation der:f5-12-variance (The variance of the count at rest is its mean) {lean="none: a sum over the steps, written out here"}
Multiply both sides of @eq:f5-12-staircase by $n$. This gives $n\,p(n) = m\,p(n-1)$. Multiply once more by $n-1$, and add over all steps:

$$ \sum n(n-1)\,p(n) = m \sum (n-1)\,p(n-1) . $$

The left side is the mean of $n(n-1) = n^2 - n$. The sum on the right is the mean of the count again, only with its steps named $n-1$, so it is $m$. Therefore $\langle n^2 \rangle - m = m^2$. The variance is the mean of the square minus the square of the mean, so it is $(m^2 + m) - m^2 = m$.
:::

The standard deviation is the root of the variance, $\sqrt{m}$. This is the first fact of Volume F1. The relative spread, the noise of @sec:two-colours-in-one-cell, is $\sqrt{m}/m = 1/\sqrt{m}$. This is why small numbers are noisy. With $m = 100$ the relative spread is 0.1. With $m = 1$ it is 1.

::: example ex:f5-12-four-messages (A gene with four messages)
A gene makes 0.4 messages in one minute, and each has a chance of 0.1 in one minute to be broken up. The mean at rest is $0.4/0.1 = 4$. The standard deviation is $\sqrt{4} = 2$ and the relative spread is $2/4 = 0.5$. The share of cells with no message is $e^{-4} = 0.018$. That is about 2 cells in 100, the answer to your first prediction.
:::

In @fig:f5-12-hill-at-rest the hill for $m = 40$ is wider in messages than the hill for $m = 4$, and narrower for its size.

::: figure fig:f5-12-hill-at-rest {fig=f5-12-hill-at-rest width=1 alt="Two bar graphs of the share of the cells against the number of messages in a cell. Panel a, mean 4: the bars at 3 and 4 are highest, at 0.195, and the bar at 0 is 0.018. Panel b, mean 40: a hill around 40 with a height of 0.063. A line above each hill marks one standard deviation to each side: 2 to 6 in panel a, about 34 to 46 in panel b."}
The count at rest, from @eq:f5-12-poisson. The line above each hill marks one standard deviation (SD) to each side. (a) Mean 4: it is 2, half of the mean. (b) Mean 40: it is about 6, less than one sixth. The scales differ.
:::

## Ask the yeast

The rule makes a prediction that can fail. Divide the variance of the counts by their mean. The ratio is 1, whatever $k$ and $g$ are. @fig:f5-12-yeast-messages shows it for six genes of yeast.

::: figure fig:f5-12-yeast-messages {fig=f5-12-yeast-messages width=0.9 alt="A graph of the variance divided by the mean against the mean number of messages in a cell. A dashed line at 1 has the words one at a time. Six filled dots for the steady genes lie near the line, with means from 2.5 to 4.4. Four open squares for the galactose genes lie far above it, with means from 7.6 to 10.6."}
Messages counted in single yeast cells. The ratio is worked out from the printed means and standard deviations of ten counts of 179 to 369 cells [@gandhi2011].
:::

::: experiment xp:f5-12-yeast-counts (Do the messages of a gene come one at a time?)
*Question.* Is the variance of the counts in single yeast cells equal to their mean?

*Method.* Messages were counted in single cells for three genes that the cell uses all the time, *MDN1*, *PRP8* and *KAP104*. Three genes for the use of the sugar galactose, *GAL1*, *GAL7* and *GAL10*, were counted 15 minutes after the cells had been given that sugar [@gandhi2011].

*Control.* The two groups were counted by the same method, so a wide spread in one of them is no fault of the counting.

*Result.* For the steady genes the ratio lies between 0.7 and 1.3. For the galactose genes it is 8.6 to 13.7.

*Rules out.* It rules out that the galactose genes make independent messages at one rate that is the same in all cells.

*Open.* A ratio near 1 fits independent steps and does not prove them, because two departures from the model can cancel.
:::

In one cell *GAL1* and *GAL10* went up and down together, for some cells had answered to the sugar and others had not yet. This is the shared part of the noise again.

A gene can also make its messages in *bursts*. It sleeps, makes several and sleeps again. In mammalian cells Arjun Raj and co-workers counted about 40 messages of one gene on average, with a variance of about 1,600, and they explained it by bursts [@raj2006].

::: check chk:f5-12-hundred-times
The mean count of a molecule grows from 4 to 400. By which factor does the standard deviation grow, and by which factor does the relative spread fall?
:::
