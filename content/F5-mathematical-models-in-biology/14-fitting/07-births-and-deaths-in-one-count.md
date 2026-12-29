---
title: Births and deaths in one count
---

In the winter of 1993, 143 whooping cranes stood on the coast of Texas. Ten winters later there were 194 [@cwsfws2005]. Chapter 2, Discrete steps, tells how this flock came back. Now ask: how many birds were born, and how many died?

You cannot say. Perhaps 51 came and none was lost. Perhaps 182 came and 131 were lost. Perhaps 1,000 came. Each story ends with 194 birds.

## One curve, many pairs

Draw the box of a population: an arrow for births goes in, an arrow for deaths goes out. If each animal has young at the rate $b$ and dies at the rate $d$, then

$$ \frac{dN}{dt} = b\,N - d\,N = (b - d)\,N, \qquad N = N_0\,e^{(b-d)t}. $$ {#eq:f5-14-birth-death}

Here $N$ is the number, $N_0$ the number at the start and $t$ the time. The second equation is the solution from Chapter 3, Rates of change. The letters $b$ and $d$ appear in it only as the *difference* $b - d$.

::: example ex:f5-14-crane-difference (What two counts of cranes give)
From 143 to 194 in ten years, @eq:f5-14-birth-death gives

<!-- bhb:allow U003 the numbers stand without their unit -->
$$ b - d = \frac{\ln(194/143)}{10} = \frac{0.305}{10} = 0.0305 $$

for each bird and year. The pairs (0.03, 0), (0.11, 0.08) and (0.53, 0.50) have this difference, within rounding.
:::

This is a valley too, but of a worse kind. In the last section the valley ended when a thick tube came in. Here it is perfectly flat, for ever. Even endless counts without any error leave it flat.

::: definition def:f5-14-identifiability (Identifiability) {lean="none: a definition for this book, in words; it holds a model and a kind of data and no statement to prove"}
A parameter of a model has **identifiability** from certain data when two different values of it can never give the same data, even if these data had no errors and no end. If two different values can, the parameter is *not identifiable* from such data.
:::

For the total count, $b - d$ is identifiable, and $b$ and $d$ are not. Raue and co-workers keep two cases apart [@raue2009]. In the one, the form of the model hides a parameter. In the other, the parameter could be seen, but the data are too few or too rough. The first case needs another *kind* of data. The second, the case of the last section, needs more or better placed data.

::: remark rem:f5-14-test-by-hand (A test before the experiment)
Write down what the model says about the thing that you will measure. Look for changes of the parameters that leave the formula as it is. Such as: add the same amount to $b$ and to $d$. Each such change is a valley without end.
:::

## The second measurement: count the young apart

A young crane in its first winter is still cinnamon brown among the white birds. So each winter the count has two numbers, the white and the brown.

From the winter of 1994 to that of 2003 they counted 182 young birds. The flock grew by 51. So $182 - 51 = 131$ birds were lost. The ten winters before each step add up to 1,688 birds. Per bird and year this makes

$$ b = \frac{182}{1688} = 0.108, \qquad d = \frac{131}{1688} = 0.078, \qquad b - d = 0.030 . $$

The difference agrees with the example, and now both rates are known. (A young bird that died before its first winter is in neither number.) It took a second *kind* of count.

## The second measurement: look at the spread

Cells in a dish wear no colours. Suppose you start many colonies with 10 cells each and count them once, after five days. In one species the cells never die and divide at 0.2 per day. In another they divide at 1.2 and die at 1.0. These numbers are made up. Both kinds of colony grow by $e^{0.2 \times 5} = 2.72$ and reach 27.2 cells on average.

But the first colonies are calm and the second are restless. Each birth and each death is a small stroke of luck (Chapter 12, Small numbers). The restless kind has eleven times as many of them, so its colonies end far apart. The *spread* knows what the mean hides.

::: derivation der:f5-14-variance (The spread of many colonies) {lean="none: the check of a formula in one differential equation, done in full in the text"}
Let $m = N_0 e^{(b-d)t}$ be the mean and $W$ the [[variance>]] of the count over many colonies. In a short time $dt$ two things change $W$.

*Old spread grows.* A colony that is ahead has more cells to divide. Each distance from the mean grows by the factor $1 + (b-d)\,dt$. A variance is a square, so it grows by $1 + 2(b-d)\,dt$.

*New spread is added.* A cell divides with the chance $b\,dt$ or dies with the chance $d\,dt$. Each event moves the count by one, up or down. Independent steps of size one add one unit of variance each, and there are $(b+d)\,m\,dt$ of them. So

$$ \frac{dW}{dt} = 2(b-d)\,W + (b+d)\,m . $$ {#eq:f5-14-variance-rate}

All colonies start alike, so $W = 0$ at $t = 0$. The solution, for $b$ not equal to $d$, is

$$ W = N_0\,\frac{b+d}{b-d}\,E\,(E - 1), \qquad E = e^{(b-d)t}. $$ {#eq:f5-14-variance}

*Check.* At $t = 0$ we have $E = 1$ and $W = 0$. Since $dE/dt = (b-d)E$, the derivative of $E^2 - E$ is $(b-d)(2E^2 - E)$, which is $2(b-d)(E^2 - E) + (b-d)E$. Multiply by $N_0(b+d)/(b-d)$. The first part becomes $2(b-d)W$ and the second $(b+d)N_0E = (b+d)m$, as it should.

*Equal rates.* When $b$ comes near to $d$, then $(E-1)/(b-d)$ comes near to $t$, and $W = 2bN_0t$. The mean stands still and the colonies still drift apart.
:::

The mean holds the difference $b - d$, and the variance brings the *sum* $b + d$ (@fig:f5-14-births-deaths). From a sum and a difference you get both numbers.

| Pair ($b$, $d$) per day | $b - d$ | Mean after 5 days | $b + d$ | Variance | Standard deviation |
| --- | --- | --- | --- | --- | --- |
| 0.2, 0 | 0.2 | 27.2 | 0.2 | 47 | 6.8 |
| 0.5, 0.3 | 0.2 | 27.2 | 0.8 | 187 | 13.7 |
| 1.2, 1.0 | 0.2 | 27.2 | 2.2 | 514 | 22.7 |

::: figure fig:f5-14-births-deaths {fig=f5-14-births-deaths width=1 alt="Panel a: a rounded box with the word cells, an arrow in marked b N and an arrow out marked d N, and below it one curve of the mean that climbs from 10 to 27.2 in five days. Panel b: three columns of forty dots each, the cells in made-up colonies after five days. For the pair 0.2 and 0 the dots lie close about 27. For 0.5 and 0.3 they are wider, and for 1.2 and 1.0 they reach from 0 to 90. A dashed line at 27.2 runs through all three."}
(a) Births go in, deaths go out, and one curve of the mean serves all three pairs. (b) Forty made-up colonies for each pair, after five days, drawn by our own program with births and deaths by chance. The mean is the same, and the spread is not.
:::

::: example ex:f5-14-rates-from-spread (Back from the spread to the rates)
<!-- bhb:allow U003 the numbers stand without their unit -->
Many colonies start with 10 cells. After five days their mean is 27.2 and their variance is 187. First, $E = 27.2/10 = 2.72$, so $b - d = \ln(2.72)/5 = 0.20$ per day. Then @eq:f5-14-variance gives

<!-- bhb:allow U003 the numbers stand without their unit -->
$$ b + d = \frac{W\,(b-d)}{N_0\,E\,(E-1)} = \frac{187 \times 0.20}{10 \times 2.72 \times 1.72} = 0.80 . $$

<!-- bhb:allow U003 the numbers stand without their unit -->
Half of the sum of both lines is $b = (0.80 + 0.20)/2 = 0.50$, and $d = 0.80 - 0.50 = 0.30$ per day.
:::

::: simulation sim:f5-14-trade (Two rates in one curve) {sim=trade}
The program `trade` makes counts of colonies in which each cell divides at the rate $b$ and dies at the rate $d$. The true rates are made up, 0.5 and 0.3 for each day. Each colony starts with 10 cells, and on each of five days the program counts 200 new colonies. It then tries to find the rates again and writes the fit to `sims/F5/trade/out/`. The means give $b - d = 0.198$, with a standard error of 0.003. But they give no more than this. The three pairs (0.2, 0), (0.5, 0.3) and (1.2, 1.0) all fit the means with the same misfit, 4.21. The colonies differ more when cells divide and die more often, so the variance gives the sum, $b + d = 0.79$ with a standard error of 0.04. Together they give $b = 0.49$ and $d = 0.30$.

*What it leaves out.* The counts have no errors, and real errors would add to the variance. A cell here can divide again at once, but a real cell needs time first.

*What to change.* In the folder `sims`, run `go run ./F5/trade -colonies 20`. With fewer colonies, the standard error of the sum grows to 0.09. Then run it with `-b 0.2 -d 0`. The means grow as before. Before you look, say if the program can see that no cell dies.
:::

The price is work. A spread needs many colonies, and errors of counting add to it and look like restlessness.

::: check chk:f5-14-two-stories
A pond holds 80 frogs in each of five years. Give two pairs of $b$ and $d$ that fit. Name one further measurement that would tell them apart.
:::

::: check chk:f5-14-level-at-rest
A substance is made at the rate $k$ and lost at the rate $g$ for each molecule, and it stays at the level $k/g$ (Chapter 3, Rates of change). Which of $k$, $g$ and $k/g$ is identifiable from the level at rest? What would you do to the cell to see the others?
:::
