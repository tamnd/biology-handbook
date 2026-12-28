---
title: The confidence interval
---

The standard error is a single number for the wobble of the mean. A reader wants more than that: a range that, in all likelihood, holds the true mean. That range is the **confidence interval**, and you build it from the mean and the standard error in one step.

::: definition def:f4-08-confidence-interval (The confidence interval of a mean)
A **confidence interval** for a mean is a range built around the sample mean so that, over many repeated samples, a stated share of such ranges hold the true mean. The 95 percent interval reaches about two standard errors either side of the mean,
$$\bar{x} \pm t\,\mathrm{SE},$$
where the multiplier $t$ is close to 2 for a moderate sample and a little larger for a small one. The 95 is the confidence level, the long-run share of such intervals that catch the true mean.
:::

The recipe is short. Take the sample mean $\bar{x}$. Work out the standard error. Reach about two standard errors each way. The multiplier is not exactly 2, because the standard error is itself a guess from the sample, so you pay a small penalty that is larger when the sample is small. The penalty comes from a shape called the t distribution, which you can read from a table or let software give you. For a sample of about 30 or more the multiplier is close to 2, and two standard errors each way is a sound rule of thumb.

::: example ex:f4-08-build-interval (The interval for the leaves)
The forty leaves had a mean of \qty{6.2}{cm}. Say their standard deviation is \qty{1.3}{cm}. The root of forty is about 6.3, so the standard error is $\qty{1.3}{cm} / 6.3 = \qty{0.21}{cm}$. The multiplier for forty units is about 2.0, so the interval reaches $2.0 \times \qty{0.21}{cm} = \qty{0.42}{cm}$ either side. The 95 percent confidence interval for the mean leaf length runs from \qty{5.8}{cm} to \qty{6.6}{cm}. You report the mean as \qty{6.2}{cm}, 95 percent confidence interval \qty{5.8}{cm} to \qty{6.6}{cm}.
:::

Three things move the width of the interval, and all three are already in your hands. A larger spread in the data widens it, through $s$. A larger sample narrows it, through the root of $n$ in the standard error. And a higher confidence level, say 99 percent instead of 95, widens it, because catching the true mean more often means casting a wider net. There is no free lunch: you can be more sure or more precise, but to buy both you must gather more units.

::: check chk:f4-08-build-it
A sample of 36 snails has a mean shell width of \qty{12.0}{mm} and a standard deviation of \qty{3.0}{mm}. Work out the standard error, then the 95 percent confidence interval for the mean, using a multiplier of 2.0. Write the result as a mean with its interval.
:::

A narrow interval and a wide interval tell a reader different things, and both are honest. A narrow interval says the mean is pinned down, either because the data vary little or because the sample is large. A wide interval says the mean could sit anywhere across a broad range, so a reader should not lean on the exact figure. The width is as much a part of the result as the mean itself, which is why a mean reported without an interval is only half a result. The next section says, with care, what the interval claims and what it does not, because the words trip up even careful people.
