---
title: The standard error
---

The spread of the mean has a name and a formula. The name is the **standard error** of the mean, and the formula says it is the standard deviation of the data divided by the square root of the sample size.

::: definition def:f4-08-standard-error (The standard error of the mean)
The **standard error** of a mean is the standard deviation of the sample mean over repeated samples. For a sample of $n$ independent units with standard deviation $s$, it is
$$\mathrm{SE} = \frac{s}{\sqrt{n}}.$$
It measures how far the sample mean is likely to sit from the true mean. It falls as the sample grows, because the root of the sample size is in the bottom.
:::

Read the formula slowly, because it holds the whole idea. On top sits $s$, the spread of the single units. If the leaves vary a lot, the mean of a few of them is a shaky guess, so a large $s$ makes a large standard error. Underneath sits $\sqrt{n}$, the square root of the sample size. As you measure more units, the bottom grows, and the standard error falls. The root is the part to hold on to: the standard error falls not with the sample size but with its square root, which is slower.

The root comes from the way variances add. The variance is the square of the standard deviation, and for independent measurements the variance of a sum is the sum of the variances.

::: proposition prop:f4-08-variance-of-mean (The variance of a mean)
Let $n$ independent measurements each have the variance $\sigma^2$. Then their mean has the variance $\sigma^2/n$.
:::

::: proof
The measurements are independent, so their variances add, and the sum has the variance $n\sigma^2$. The mean is the sum divided by $n$, and that divides the variance by $n^2$. The result is $n\sigma^2/n^2 = \sigma^2/n$.
:::

::: lean prop:f4-08-variance-of-mean
:::

Take the square root of $\sigma^2/n$ and you have $\sigma/\sqrt{n}$. You do not know $\sigma$, the standard deviation of the population, so the standard error puts the standard deviation $s$ of your sample in its place.

That square root has a plain cost. To halve the standard error, you do not double the sample, you quadruple it, because you must double the root and the root of four is two. @fig:f4-08-root-n draws the fall. The curve drops steeply at first, so the first few extra units buy a lot of certainty, and then it flattens, so the hundredth unit buys far less than the tenth. A study that wants a tight hold on its mean pays for it in units, four times as many for each halving, and at some point the price is not worth paying.

::: figure fig:f4-08-root-n {fig=f4-08-root-n width=0.8 alt="A curve on axes. The horizontal axis is the sample size n, from 1 to 100. The vertical axis is the standard error. The curve starts high at small n, drops steeply up to about n equals 10, then flattens and creeps down slowly towards the right. Four points are marked with dashed lines: at n equals 4 the standard error is half its value at n equals 1, at n equals 16 it is a quarter, at n equals 64 it is an eighth. A note reads to halve the standard error, quadruple the sample."}
The standard error against sample size. It falls with the square root of the sample size, so it drops fast for the first few units and then flattens. Each halving of the standard error costs four times the sample, marked at 4, 16 and 64.
:::

::: example ex:f4-08-work-it-out (The standard error of the fish)
The 25 fish of the last section have a standard deviation of \qty{10}{g}. The square root of 25 is 5, so the standard error of the mean is $\qty{10}{g} / 5 = \qty{2}{g}$. The sample mean of \qty{40}{g} is likely to sit within a couple of grams of the true mean. For a sample of 2500 fish with the same spread, the root is 50, so the standard error is $\qty{10}{g} / 50 = \qty{0.2}{g}$, ten times tighter, bought with a hundred times the fish.
:::

A word on the sampling distribution, which is what the standard error describes. Imagine drawing your sample of $n$ units again and again, each time working out the mean, and making a histogram of all those means. That histogram is the sampling distribution of the mean. Its centre sits at the true mean, and its spread is the standard error. You never draw it in practice, because you take one sample, not thousands. The power of the formula is that it hands you the spread of that imagined histogram from the one sample you did take, using only $s$ and $n$.

::: check chk:f4-08-compute-se
A sample of 100 beetles has a mean wing length of \qty{8.0}{mm} and a standard deviation of \qty{1.5}{mm}. Work out the standard error of the mean. Then say how large a sample you would need to halve that standard error.
:::

Two cautions before the next step. First, the $n$ in the formula is the number of independent units, the biological replicates of Chapter 4, not the number of measurements. If you measure one leaf ten times, $n$ is one, not ten, and no amount of remeasuring shrinks the standard error. Second, the formula gives the standard error of a mean. Other quantities, such as a median or a proportion, have their own standard errors with their own formulas, and the next chapters build some of them. For now, the mean is enough, because it carries most of the work in biology.
