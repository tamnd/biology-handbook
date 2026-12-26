---
title: Solutions
---

## Are you ready?

::: answer chk:f4-11-ready
1. The mean is the sum of the numbers divided by how many there are.
2. The standard deviation measures how far the values of a group typically sit from their mean, the width of the scatter.
3. The standard deviation measures the spread of the single values and does not shrink as you measure more. The standard error measures the spread of the mean itself and shrinks as the sample grows, because the mean of many values steadies.
4. One shuffle stands for one way the group labels could have fallen if the treatment made no difference, so the many shuffles together show how large a gap chance would give.
5. A p value of 0.02 says that if there were no real effect, data as far from no effect as those seen would turn up about 2 times in 100.
:::

## Check yourself

::: answer chk:f4-11-which-stronger
The first study, with the tight groups. The gap is the same in both, so the signal is the same, but the first has a smaller spread and so a smaller noise, which makes its t statistic larger and its gap stand clearer of the scatter. What differs between the studies is the noise, not the signal.
:::

::: answer chk:f4-11-variances-add
Because for two independent quantities the variances add, not the standard deviations. The gap is a difference of two means that each wobble on their own, so the variance of the gap is the sum of the two variances, and the standard error is the square root of that sum. Adding the two standard errors instead would overstate the noise, since it ignores that two independent wobbles partly cancel.
:::

::: answer chk:f4-11-why-fatter
Because the noise on the bottom of t is not known but estimated from the same small sample. A small sample sometimes lands tight, so its spread comes out too small, the noise comes out too small, and t comes out large with no real effect behind it. The t curve has to allow for this risk, and it shows up as fatter tails. The normal bell assumes the bottom is a fixed, known number, so it has no room for the risk.
:::

::: answer chk:f4-11-read-interval
The interval gives the size of the effect, not only that it is not zero. It says the true gap is unlikely to be smaller than about 0.8 millimetres or larger than about 4.0 millimetres, so the reader learns how large the effect is and how surely it is pinned down, where the bare verdict gives only a yes.
:::

::: answer chk:f4-11-when-pair
The paired design is sharper when the matched units share a real nuisance, as littermates share the differences between litters, because pairing cancels that nuisance and leaves a tight set of differences. It wastes its effort when the pairs are no more alike than units drawn at random: then there is no shared nuisance to cancel, and you have spent a degree of freedom for no gain, so the plain two-group test would have been better.
:::

::: answer chk:f4-11-recall
1. Two groups drawn from the same source always differ a little by luck, so a gap on its own cannot tell a real effect from luck. You weigh it against the spread within the groups.
2. The t statistic is the gap between the two means, the signal, over the standard error of that gap, the noise. It has no units because signal and noise are both measured in the units of the data, which cancel.
3. The spread on the bottom of t is estimated from the same small sample and can come out too small, inflating t; the t curve carries that risk as fatter tails.
4. The degrees of freedom count the amount of data behind the estimate of spread. As they grow the estimate firms and the t curve rises to meet the normal bell.
5. The paired test takes the difference within each pair, turning two groups into one sample of differences, and tests whether their mean is far from zero. Pairing cancels the nuisance the pair shares, so a small effect the two-group test buries in the noise can show.
6. Reach for the permutation test when the groups are small, lopsided or hold a far value, because it makes no demand on the shape of the data.
:::

## Problems

::: answer exr:f4-11-read-two-columns
1. The first study, with the tight columns, has the larger t. 2. The noise changed, not the signal. 3. The first study gives the stronger evidence.
:::

::: solution exr:f4-11-read-two-columns
Both studies have the same gap between the means, so the signal is the same. In the first the scatter within each group is small, so the noise is small and the t statistic, the gap over the noise, is large. In the second the scatter is wide, the columns overlap, the noise is large and t is small. The only thing that changed is the noise, and because the first study has the smaller noise it gives the stronger evidence that the gap is more than luck.
:::

::: answer exr:f4-11-compute-t
1. The gap is 48 minus 42, which is 6 centimetres. 2. The standard error of the gap is the root of 36 over 12 plus 25 over 12, which is the root of 3 plus about 2.08, the root of about 5.08, about 2.25 centimetres. 3. The t statistic is 6 over 2.25, about 2.7. A gap about two and a half times its own noise is fairly strong evidence of a real difference.
:::

::: solution exr:f4-11-compute-t
The signal is the gap between the means, 48 minus 42, which is 6 centimetres. For the noise, work out the variance of each mean: for the treated group 6 squared over 12, which is 36 over 12, or 3.0; for the control group 5 squared over 12, which is 25 over 12, or about 2.08. Add them for the variance of the gap, 3.0 plus 2.08, about 5.08, and take the root for the standard error of the gap, about 2.25 centimetres. The t statistic is the gap over this noise, 6 over 2.25, about 2.7. Read against the t curve for the 22 degrees of freedom here, a value of 2.7 lies well out in the tail, so the gap is fairly strong evidence of a true difference.
:::

::: answer exr:f4-11-which-form
1. The pooled form assumes the two groups have the same spread. 2. A treatment often changes the scatter as well as the mean, so the treated group spreads more or less than the control. 3. Use Welch's form, which keeps the two spreads apart, unless you have a firm reason to believe they match.
:::

::: solution exr:f4-11-which-form
Pooling combines the two sample spreads into one before dividing, which only makes sense if the two groups truly share a spread. In biology a treatment that shifts the mean often shifts the scatter too: it may help some units more than others, or push some to a ceiling. Then the two spreads differ and the pooled form gives the wrong noise. Welch's form carries each group's own spread and size, so it holds whether the spreads match or not, and it costs little when they do match. So use Welch's form as the rule and pool only with a firm reason.
:::

::: answer exr:f4-11-df-and-tails
1. The test on 4 degrees of freedom gives the larger p value. 2. The degrees of freedom measure how much data stands behind the estimate of spread. 3. The curve for 40 degrees of freedom is nearly the same as the normal bell.
:::

::: solution exr:f4-11-df-and-tails
With fewer degrees of freedom the t curve has fatter tails, so a given t has more of the curve beyond it, which is a larger p value. The test on 4 degrees of freedom therefore gives the larger p, and the same t of 2.5 is weaker evidence there than on 40 degrees of freedom. The degrees of freedom count the data behind the spread estimate, here tied to how many units were measured; the more there are, the firmer the estimate and the thinner the tails. By 40 degrees of freedom the t curve has drawn so close to the normal bell that the two give nearly the same p.
:::

::: answer exr:f4-11-paired-or-not
1. A two-group test: the mice are split at random into two separate groups, not matched. 2. A paired test: the same ten leaves are measured twice, so each leaf is its own pair. 3. A paired test: the littermate pairs are matched, one treated at random within each pair.
:::

::: solution exr:f4-11-paired-or-not
A paired test fits when each treated unit has a matched control and the two share a nuisance. In the first study the twenty mice are split at random into two heaps with no matching, so the two-group test fits. In the second the same ten leaves give a before and an after, so each leaf is matched to itself and the differences within a leaf are the data for a paired test, which cancels the leaf-to-leaf differences. In the third the pairs of littermate pigs are matched by birth and split within each pair, so a paired test fits and cancels the differences between litters.
:::

::: answer exr:f4-11-compute-paired
1. The mean of the differences is 0.5 units and their standard deviation is about 0.14 units. 2. The standard error is about 0.14 over the root of 6, about 0.058, so the paired t is 0.5 over 0.058, about 8.7. 3. There are 5 degrees of freedom, and a t that large says the change is real beyond reasonable doubt.
:::

::: solution exr:f4-11-compute-paired
The six differences are 0.4, 0.6, 0.5, 0.3, 0.7 and 0.5, which add to 3.0, so their mean is 0.5 units. Their deviations from 0.5 are minus 0.1, 0.1, 0, minus 0.2, 0.2 and 0, whose squares add to 0.10; divide by one less than six, that is by 5, to get 0.02, and take the root for a standard deviation of about 0.14 units. The standard error of the mean difference is 0.14 over the root of 6, about 0.058 units, and the paired t statistic is the mean difference over its standard error, 0.5 over 0.058, about 8.7, on 5 degrees of freedom. A value this far out leaves no reasonable doubt that the marker changed.
:::

::: answer exr:f4-11-interval
1. The interval is 6 plus or minus 2.07 times 2.25, that is 6 plus or minus about 4.7, from about 1.3 to about 10.7 centimetres. 2. It does not include zero, so the test is significant at the 5 per cent level. 3. It gives the size of the effect and how surely it is pinned down, not only that it is not zero.
:::

::: solution exr:f4-11-interval
A 95 per cent confidence interval reaches out from the gap by the multiplier times the standard error: 2.07 times 2.25 centimetres is about 4.7 centimetres. So the interval runs from 6 minus 4.7 to 6 plus 4.7, from about 1.3 to about 10.7 centimetres. Since zero lies outside this range, the data rule out no difference at the 5 per cent level, which is the same message a p value below 0.05 would give. The interval carries more than the p value: it says the true gap is likely between about 1.3 and 10.7 centimetres, so the reader sees how large the effect is and how wide the uncertainty, not merely that it is not zero.
:::

::: answer exr:f4-11-pairing-gain
1. The five changes are 6, 8, 7, 4 and 6 beats a minute, with a mean of 6.2. 2. Their standard deviation is about 1.5, the standard error about 0.66, and the paired t is 6.2 over 0.66, about 9.3, so the changes are tight and far from zero. 3. The people differ far more from each other than the change differs within a person, so a two-group test drowns the change in the person-to-person spread, while pairing cancels it.
:::

::: solution exr:f4-11-pairing-gain
The within-person changes are the after minus the before: 146 minus 140 is 6, 170 minus 162 is 8, 158 minus 151 is 7, 142 minus 138 is 4, and 161 minus 155 is 6, so the changes are 6, 8, 7, 4 and 6, with a mean of 6.2 beats a minute. Their standard deviation is about 1.5, so the standard error is 1.5 over the root of 5, about 0.66, and the paired t is 6.2 over 0.66, about 9.3 on 4 degrees of freedom: a clear change. Now look at the raw columns. The before values run from 138 to 162 and the after from 142 to 170, so each column spreads by more than 20 beats a minute from person to person. A two-group test would set the 6.2 change against that person-to-person spread, a noise of about 7 beats a minute, and find a t near 1, nothing. Pairing works within a person, so the person-to-person spread cancels and only the tight changes are left, which is why the paired test sees what the two-group test cannot.
:::

::: hint exr:f4-11-design
Think of the warmth of the plots as a nuisance, like the litter a mouse comes from in the chapter. A two-group design lets the warmth scatter into both groups and swell the noise. How could you make the warmth the thing you match on, so it cancels?
:::

::: answer exr:f4-11-design
A two-group design assigns the twenty plots at random, ten fertilised and ten not; the warm and cool plots then land in both groups by luck, so the warmth adds to the spread and swells the noise. A paired design forms ten pairs of plots that are equally warm, perhaps two neighbours, and within each pair tosses a coin for which gets the fertiliser; the warmth is then matched within a pair and cancels in the within-pair difference. The paired design catches a small effect more surely, and it is the blocking of Chapter 3 with blocks of size two: you match on the known nuisance and randomise within each block.
:::

::: hint exr:f4-11-permutation-link
Ask which part of the t statistic a far value harms, the gap on top or the noise on the bottom, and what shape the t curve assumes. Then recall what the permutation test counts instead of reading a curve.
:::

::: answer exr:f4-11-permutation-link
A far value harms both parts of t: it drags the mean, which is the signal, and it swells the spread, which is the noise, and it breaks the bell shape the t curve assumes, so the p value read off the curve is not to be trusted. The permutation test shuffles the fourteen labels between the two groups many times, works out the gap for each shuffle, and counts how often the shuffled gap reaches the observed one; that share is a p value found by direct count, resting on no curve and no assumption about shape. For these data, trust the permutation test, because a single far value throws the t curve but not the count.
:::
