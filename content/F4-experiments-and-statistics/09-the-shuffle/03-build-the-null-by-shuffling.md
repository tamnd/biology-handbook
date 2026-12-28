---
title: Build the null by shuffling
---

You now have the two pieces the test needs: the thought that the labels are arbitrary under the dull claim, and a single number, the difference of means, that scores any deal of them. Put the two together. Take the six root lengths, deal the two tags across them in every way the chance device could have, and work out the difference of means for each deal. The result is a list of the values the statistic takes when the labels mean nothing. That list is the yardstick you measure your real result against, and building it is the heart of the test.

Begin by counting the deals. You are choosing which three of the six roots carry the treated tag; the other three carry the control tag. The number of ways to choose three things out of six is twenty. That is small enough to list every one by hand, which is what makes this example a good place to learn the method. For a larger sample the list runs to millions, and @sec:how-many-shuffles says what to do then, but here you can see the whole thing.

For each of the twenty deals, add the three treated roots, divide by three for the treated mean, do the same for the control three, and take the difference. The six numbers are 11, 14, 17, 20, 23 and 26, and their whole total is 111, so once you know the treated total the control total is 111 take away it, and the difference of means is the treated total take away the control total, divided by three. Working through all twenty deals gives the tally below: the value of the statistic, and how many of the twenty deals produce it.

| Difference of means (mm) | Number of deals |
| --- | --- |
| $-9$ | 1 |
| $-7$ | 1 |
| $-5$ | 2 |
| $-3$ | 3 |
| $-1$ | 3 |
| $+1$ | 3 |
| $+3$ | 3 |
| $+5$ | 2 |
| $+7$ | 1 |
| $+9$ | 1 |

This tally is the **null distribution** of the statistic: the set of values the difference of means takes across every shuffle of the labels, together with how often each value comes up, when the labels carry no information. It is the picture of pure chance for this experiment, built from your own six numbers and nothing else.

::: definition def:f4-09-null-distribution (Null distribution)
The null distribution of a test statistic is the set of values the statistic takes, with how often each comes up, when the claim that the treatment did nothing holds. For a permutation test you build it by working out the statistic under the shuffles of the labels. It is the yardstick the real result is read against: a result far out in the tail of the null distribution is one that chance on its own rarely gives.
:::
 @fig:f4-09-null-distribution draws it as a histogram, one bar for each value, the bar as tall as the count. The shape is even on both sides of zero, because every deal has a mirror deal that swaps the two tags and flips the sign of the difference. Most deals land near the middle, where high and low roots are mixed into both groups, and the wide gaps at the two ends are rare.

::: figure fig:f4-09-null-distribution {fig=f4-09-null-distribution width=0.85 alt="A histogram of the difference of group means over all twenty deals of the labels. The horizontal axis runs from minus nine to plus nine millimetres in steps of two; the vertical axis is the number of deals, from zero to three. The bars, from left to right, have heights one, one, two, three, three, three, three, two, one, one, so the shape is a symmetric mound centred on zero with no bar exactly at zero. The far right bar, at plus nine, is shaded and an arrow above it reads observed, nine millimetres. That bar is the only deal as wide as the real result."}
The null distribution of the difference of means, drawn as a histogram over all twenty deals. The mound sits on zero, where mixed groups give a small gap, and the wide gaps are rare. The shaded bar at the far right is the real result, nine millimetres, and it is the single widest gap any deal produced.
:::

Building this list by shuffling the labels is the whole method, and it has a name. A **permutation test** builds the null distribution of a statistic by working out the statistic under every way the labels could be permuted across the data, then reads the real result against that distribution. It needs no named curve and no formula for the spread of the statistic, because it makes its own yardstick by rearranging the data in front of it. The same recipe fits any statistic and any two groups: fix the measurements, shuffle the labels, score each shuffle, and collect the scores.

::: definition def:f4-09-permutation-test (Permutation test)
A permutation test compares two or more groups by shuffling the group labels across the pooled measurements. For each shuffle it works out a chosen test statistic, which builds the null distribution of that statistic, and it reads the real result against that distribution to give the p value. It rests on the labels being arbitrary under the claim that the treatment did nothing, and it assumes no named shape for the statistic.
:::

::: lean def:f4-09-permutation-test
:::

::: check chk:f4-09-mirror
The tally shows one deal giving a difference of plus nine and one deal giving minus nine. Name the two deals, in terms of which three roots are treated, and say in one sentence why every deal in the list is paired with a mirror deal of the opposite sign.
:::

The list is built. The real result, 9 millimetres, sits at the far right of it, matched by the single deal that put the three longest roots in the treated group. What that position means for the strength of the evidence is the next step: you read the p value off this distribution by counting the deals that reach as far as your result.
