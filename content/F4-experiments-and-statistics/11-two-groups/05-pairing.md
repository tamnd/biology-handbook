---
title: Pairing
---

Sometimes the two groups are not two separate heaps of units but a set of matched pairs. You grow two seedlings in each pot, one treated and one not. You measure the same leaf before a spray and after. You take littermate mice two at a time, give one the new feed and one the old. In each pair the two units are alike in the ways that matter, by birth or by place or by being the same unit twice, so the pair shares the nuisances that make units differ. The two-group test of the sections before throws this matching away, because it treats all the treated units as one heap and all the controls as another, independent, heap. When the units are paired, you can do better.

The idea is to work within each pair. For every pair, take the difference between the treated unit and its matched control:

$$ d = x_\text{treated} - x_\text{control}. $$

Now you have one sample, the differences, one number per pair. If the treatment does nothing, these differences scatter around zero; if it adds a little, they centre on a small positive number. So the two-group question becomes a one-group question: is the mean of the differences, $\bar{d}$, far enough from zero to rule out luck? You answer it with a t statistic of the same shape as before, the signal $\bar{d}$ over its noise, where the noise is the standard error of the differences, $s_d / \sqrt{n}$, built from the spread of the differences and the number of pairs:

$$ t = \frac{\bar{d}}{s_d / \sqrt{n}}. $$

The degrees of freedom are $n - 1$, one for each pair bar the one lost to the mean of the differences.

::: definition def:f4-11-paired-t-test (The paired t test)
The **paired t test** is used when the two groups are matched unit for unit. It takes the difference within each pair, reducing the two groups to one sample of differences, and tests whether the mean of the differences is far enough from zero to rule out chance. It is a one-group t test on the differences, with degrees of freedom one less than the number of pairs.
:::

Why go to the trouble of pairing? Because it removes a nuisance. @fig:f4-11-paired-differences shows the point on a study of weight gain in eight pairs of littermate mice, where one of each pair got a new feed. The litters differ a lot: some pairs gain near 20 grams, some near 28, so the raw columns of treated and control weights are spread wide, from litter to litter, by the nuisance of which litter a mouse came from. That litter-to-litter spread has nothing to do with the feed, but the two-group test cannot tell it apart from the feed, so it buries the feed's small effect in the noise. Pairing cancels it. The difference within a pair is between two littermates, so it is free of the litter the pair came from. What is left in the differences is the effect of the feed and little else.

::: figure fig:f4-11-paired-differences {fig=f4-11-paired-differences width=0.95 alt="Two panels about eight pairs of littermate mice. The left panel, headed the two groups, has a control column and a treated column of weight-gain points in grams, each spread widely from about 20 to 29, with a thin line joining each control point to its treated littermate. Every joining line slopes gently upward, so the treated mouse of each pair gained a little more than its control, but the wide scatter of the columns hides this because the columns overlap almost completely. The right panel, headed the differences, shows the eight within-pair differences as one column of points, all bunched tightly between 0.7 and 1.4 grams, well above a marked line at zero. The caption notes the wide spread of the two columns cancels in the differences, which are tight and clearly above zero."}
The same eight pairs, two ways. On the left the treated and control columns are spread wide by the difference between litters, and the two overlap so much that the feed's effect is lost, though every joining line tilts the same way. On the right the within-pair differences are drawn as one column: the litter-to-litter spread has cancelled, the differences are tight, and they sit well above zero. Pairing turned a buried effect into a clear one.
:::

The numbers make the gain plain. The eight within-pair differences are 1.3, 0.9, 1.2, 0.7, 1.4, 0.8, 1.2 and 0.9 grams. Their mean is $\bar{d} = 1.05$ grams and their standard deviation is $s_d = 0.26$ grams, so the standard error is $0.26 / \sqrt{8} = 0.09$ grams and the paired t statistic is $1.05 / 0.09 = 11.6$ on 7 degrees of freedom, far beyond any reasonable doubt. Now analyse the same measurements as two independent groups, ignoring the pairing. The treated and control weights each spread by about 2.8 grams from litter to litter, so the standard error of the gap balloons to about 1.4 grams, and the two-group t statistic falls to 1.05 over 1.4, near 0.75, which says nothing at all. Same data, same gap of 1.05 grams, and the test swings from overwhelming to empty depending on whether you use the pairing. The matching was the whole of the gain.

::: check chk:f4-11-when-pair
You can study a treatment with ten pairs of littermate mice, or with twenty unrelated mice split at random into two groups of ten. When does the paired design give the sharper test, and when does it waste its effort?
:::

Two cautions close the chapter. First, pairing has to be built into the design before the data are collected: you match the units, then split each pair at random, one to each group. You cannot pair units after the fact by sorting them to look alike, for that is choosing the comparison to suit the answer. Pairing is the blocking of Chapter 3 with blocks of size two, and like all blocking it must be set before you see the results. Second, pairing pays only when the matched units are more alike than two units drawn at random; if the pairs are no more alike than strangers, you spend a degree of freedom for nothing and the plain two-group test is better. Pair when the matching holds a real nuisance still, as littermates hold their litter, and the reward is a test that sees through noise the two-group form is blind to.
