---
title: The likelihood of what you saw
---

In a brewery the yeast has to be counted. A drop of the liquid goes under the microscope, on a glass plate with a fine grid. You count the cells in one square: five. How many cells does a square of this liquid hold *on average*?

One who asked this wrote as "Student". The name hid William Sealy Gosset, a chemist at the Guinness brewery. In 1907 Student stirred yeast cells into warm gelatine, let it set on the plate so that nothing moved, and counted all 400 squares [@student1907].

Gaps and squares do not fit well here. A count is a whole number, it cannot fall below zero, and small counts scatter less than large ones. We need a measure of distance that knows how the data come about.

## Chance, in the usual direction

Suppose that the cells land in the squares independently of one another. Then a square with $\mu$ cells on average holds exactly $x$ cells with the chance

$$ P(x) = e^{-\mu}\,\frac{\mu^x}{x!}, $$ {#eq:f5-14-poisson}

where $x! = 1 \times 2 \times \dots \times x$. This is the rule of Poisson, and Chapter 12, Small numbers, shows where it comes from. Here $\mu$ is *fixed* and $x$ runs through 0, 1, 2 and so on. The chances of all possible counts add up to 1.

## The same formula, read the other way

But you do not know $\mu$. You know $x$: you saw five cells. So hold $x = 5$ and let $\mu$ run. How probable would five cells have been, if the average were 2? Or 10?

| Average $\mu$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Chance of seeing 5 | 0.003 | 0.036 | 0.101 | 0.156 | 0.175 | 0.161 | 0.128 | 0.092 | 0.038 |

For $\mu = 2$ the chance is $e^{-2} \times 2^5/120 = 0.1353 \times 32/120 = 0.036$. An average of 5 makes the five cells least surprising. But 4 and 6 do nearly as well. An average of 1 does badly: it needs a stroke of luck that comes three times in a thousand.

This row of numbers is a new kind of thing. It is not a chance of $\mu$. The average of the liquid is one fixed number, and nobody threw dice for it. The row says how well each $\mu$ *explains* the data that you have. @fig:f5-14-likelihood shows both ways to read the formula.

::: definition def:f5-14-likelihood-function (Likelihood function) {lean="none: a name for a known formula read with the data held fixed, with no statement to prove"}
Take a model that gives the chance of each possible result. Hold the data that you saw fixed, and let the parameters run. The chance of these data, as a function of the parameters, is the **likelihood function** $L$. The parameters with the largest $L$ are the **maximum likelihood** estimate.
:::

::: figure fig:f5-14-likelihood {fig=f5-14-likelihood width=1 alt="Panel a: a bar for each count from 0 to 12, the squares out of 400 that the model expects for an average of 4.68, highest at 4 with 74. Thirteen dots, the counts of Student, lie near the tops of the bars. Panel b: a smooth hump, the chance of seeing five cells against the average from 0 to 14, with its highest point 0.175 at 5."}
One formula, read in two directions. (a) The average is fixed at 4.68, and the count runs. Bars: the squares out of 400 that the model expects. Dots: the squares that Student found. (b) The count is fixed at 5, and the average runs: the likelihood of one square. Counts from Student [@student1907], as reprinted in [@perkins2012].
:::

## Many squares

For independent squares the chances multiply. The first five squares of Student's table hold 2, 2, 4, 4 and 4 cells. So the likelihood is $L = P(2)\,P(2)\,P(4)\,P(4)\,P(4)$. With 400 squares it is a product of 400 small numbers, far below what a pocket calculator can show.

The logarithm helps. It turns the product into a sum, and it is largest at the same place, because $\ln$ always climbs.

::: derivation der:f5-14-poisson-mean (The best average is the mean) {lean="none: one derivative, done in full in the text"}
For one square, @eq:f5-14-poisson gives $\ln P(x) = -\mu + x\ln\mu - \ln x!$. Now add over $n$ squares that hold $T$ cells together:

<!-- bhb:allow U002 words inside a formula -->
$$ \ln L = -n\mu + T\ln\mu - (\text{a number without } \mu). $$ {#eq:f5-14-log-likelihood}

The derivative with respect to $\mu$ is $-n + T/\mu$. It is zero at $\mu = T/n$. Below this point it is positive and above it is negative, so this is the highest point.

*In words.* The average that makes the counts least surprising is their mean.
:::

For the five squares the best average is $16/5 = 3.2$. For all 400, with 1,872 cells, it is $1872/400 = 4.68$. A long road to an old friend. But now you know *why* you take the mean, and under which assumption. And the same road works for other models.

## Least squares is a likelihood too

The rates of invertase are no counts. Suppose instead that each measured rate is the true rate plus an error from a normal curve, the bell of Volume F4, with the same standard deviation $\sigma$ for each tube. The height of the bell at a gap $g$ is a fixed number times $e^{-g^2/(2\sigma^2)}$.

Multiply the seven heights. In the exponent the squared gaps *add up*. So

$$ \ln L = -\frac{(\text{gap}_1)^2 + \dots + (\text{gap}_7)^2}{2\sigma^2} + \text{a fixed number} = -\frac{M}{2\sigma^2} + \text{a fixed number}. $$ {#eq:f5-14-normal-likelihood}

The likelihood is largest where the misfit is smallest: look at the minus sign. So least squares *is* maximum likelihood, when the errors are independent, normal and equally large. This also says when it is not. On the upside-down plot of @sec:the-old-straight-line-plot the errors are not equally large. There, least squares uses a likelihood that does not belong to the data.

So first ask: *how do these data get their errors?* Write the chance down, and the likelihood gives you the distance.

::: check chk:f5-14-likelihood-ratio
Use the table for one square with 5 cells. How many times as probable are the five cells with the average 4 as with the average 2? Does this mean that the average is 4 with a chance of 81 percent?
:::
