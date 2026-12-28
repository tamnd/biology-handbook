---
title: Summary
---

- A gap between two group means cannot be read on its own, because two groups drawn from the same source always differ a little by luck. You weigh the gap, the signal, against the spread within the groups, the noise: the same gap is strong evidence when the groups are tight and no evidence when they are spread (@sec:signal-over-noise, @def:f4-11-t-test).
- The t statistic is the signal over the noise: the difference of the two means divided by the standard error of that difference, which adds the variance of each mean, $s_1^2 / n_1$ and $s_2^2 / n_2$, and takes the root (@def:f4-11-t-statistic). It is a pure number that counts how many noise-widths of gap you have, and Welch's form keeps the two spreads apart so the groups need not spread the same way.
- You read t against the t distribution, which is wider in the tails than the normal bell because the spread on the bottom of t is estimated from the same small sample and may come out too small (@sec:the-t-distribution). The width is set by the degrees of freedom, the amount of data behind the spread estimate; as they grow the t curve rises to meet the normal (@def:f4-11-degrees-of-freedom).
- Worked by hand, a two-group comparison runs: gap, then noise from the two spreads and sizes, then t, then a reading against the curve for a p value, and a confidence interval that gives the gap as a range rather than a verdict (@sec:a-worked-comparison). The t test and the permutation test of Chapter 9 answer the same question and agree on bell-like data.
- When the units are matched unit for unit, the paired t test takes the difference within each pair, turning two groups into one sample of differences and testing whether their mean is far from zero (@def:f4-11-paired-t-test). Pairing cancels the nuisance the pair shares, so it can see an effect the two-group test leaves buried in the noise (@sec:pairing).

@fig:f4-11-summary puts the chapter on one picture.

::: figure fig:f4-11-summary {fig=f4-11-summary width=0.9 alt="A single picture of the t test. At the top left a large fraction: the top labelled signal, the gap between two means, drawn as two short lines a gap apart; the bottom labelled noise, the spread within the groups, drawn as a band; and an equals sign leading to a pure number t. To the right of the fraction a small t curve with its fatter tails marked, the place you read t against. Along the bottom a strip shows the paired idea: two columns joined pair by pair collapse into one tight column of differences above a zero line. A banner reads gap over spread, read against the t curve."}
The chapter in one picture. The t statistic is the gap over the spread, a pure number read against the t curve, whose tails are fatter for a small sample. When the units are paired, the two spread columns collapse into one tight column of within-pair differences, and the test reads whether that column sits above zero.
:::

## New terms

| New term | Section |
| --- | --- |
| t statistic | @sec:building-the-t |
| paired t test | @sec:pairing |

The chapter also revisits the t test, first met in school Volume S25, and the degrees of freedom, first met in Volume G1.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $t$ | the t statistic, the gap between two means over the standard error of the gap | @sec:building-the-t |
| $d$ | the difference within a matched pair | @sec:pairing |
| $\bar{d}$ | the mean of the paired differences | @sec:pairing |

The chapter reuses three symbols from earlier in the volume: the sample mean $\bar{x}$, the sample standard deviation $s$ and the sample size $n$.

## Recall

Close the book and answer on paper. The last question goes forward in this volume.

::: check chk:f4-11-recall
1. Why can a gap between two group means not be read on its own, and what do you weigh it against?
2. Write the t statistic for two groups in words, naming the signal and the noise, and say why t has no units.
3. Why is the t distribution wider in the tails than the normal bell for a small sample?
4. What do the degrees of freedom count, and what happens to the t curve as they grow?
5. What does the paired t test do with the two groups, and why can pairing see an effect the two-group test misses?
6. When would you reach for the permutation test of Chapter 9 rather than the t test? (This chapter, looking back to Chapter 9.)
:::
