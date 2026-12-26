---
title: Building the t
---

The signal is the gap between the two means. Write the mean of the first group as $\bar{x}_1$ and the mean of the second as $\bar{x}_2$, so the signal is

$$ \bar{x}_1 - \bar{x}_2. $$

Now for the noise. Each mean has a wobble of its own: if you ran the study again with fresh units, each mean would land a little differently, and Chapter 8 called the typical size of that wobble the standard error of the mean. For a group of $n$ units with standard deviation $s$, that standard error is $s / \sqrt{n}$. The gap is a difference of two means, so its wobble is built from the wobble of each. The rule from Chapter 7 is that for two independent quantities the variances add, never the standard deviations. The variance of the first mean is $s_1^2 / n_1$ and of the second is $s_2^2 / n_2$, so the variance of the gap is their sum, and the standard error of the gap is the square root:

$$ \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}. $$

This is the noise: the typical distance the gap would wander from one run of the study to the next if nothing but luck were at work. Notice that it carries both spreads, $s_1$ and $s_2$, and both sizes, $n_1$ and $n_2$. A wider spread lifts the noise; a larger sample lowers it, because the $n$ sits under the spread. So a wide, scattered group can still give a small noise if you measure enough units, which is why sample size matters as much as spread.

The t statistic sets the signal over the noise:

$$ t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\dfrac{s_1^2}{n_1} + \dfrac{s_2^2}{n_2}}}. $$

::: definition def:f4-11-t-statistic (The t statistic)
The **t statistic** is the gap between two group means divided by the standard error of that gap. The top is the signal, the difference the study set out to measure. The bottom is the noise, the typical size of the gap that chance would give. The statistic is a pure number with no units: it counts how many noise-widths of gap the data hold. A value near zero says the gap is the size of the noise; a value of three or four says the gap stands well clear of it.
:::

The units cancel because signal and noise are both measured in the units of the data, millimetres over millimetres, grams over grams, so t is the same number whatever you measured in. That is what lets one curve serve every t test. It also means you can read a t at sight once you have the habit: a t of 1 is a gap the size of its own noise, nothing to report; a t of 3 is a gap three times its noise, hard to reach by luck.

The form above keeps the two spreads apart, each group bringing its own $s$ and its own $n$. This is Welch's form, and it is the safe one to use, because it makes no demand that the two groups spread the same way [@welch1947]. An older form assumes the two spreads are equal and pools them into one combined spread before dividing. The pooled form is a little tidier on paper and was the only practical choice before computers, but it misleads when one group is far more spread than the other, which is common in biology where a treatment often changes the scatter as well as the mean. Use Welch's form unless you have a firm reason to believe the two spreads match. The worked comparison in @sec:a-worked-comparison uses it throughout.

Whichever form you use, the shape is the same: a gap on top, a noise built from spreads and sizes on the bottom, and a pure number as the result. The next section asks what curve to read that number against, and why the curve depends on how much data you have.

::: check chk:f4-11-variances-add
To build the noise, you add the variance of the first mean, $s_1^2 / n_1$, to the variance of the second, $s_2^2 / n_2$, and then take a square root, rather than adding the two standard errors. Why add the variances and not the standard errors?
:::
