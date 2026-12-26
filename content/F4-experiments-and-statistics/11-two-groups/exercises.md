---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each one, ask: what is the signal, what is the noise, and how much data stands behind the noise?

::: exercise exr:f4-11-read-two-columns {level=1 kind=context}
Two studies each draw their treated and control groups as columns of points. In the first study the two columns are tight and the treated column sits well above the control, with a gap about three times the scatter. In the second study the gap between the means is the same, but each column is spread so wide that the two overlap down most of their length.

1. Which study has the larger t statistic, and why?
2. Say what has changed between the studies, the signal or the noise.
3. Say which study gives the stronger evidence of a real effect.
:::

::: exercise exr:f4-11-compute-t {level=1 kind=data}
A treated group of 12 plants has a mean height of 48 centimetres with a standard deviation of 6 centimetres. A control group of 12 plants has a mean of 42 centimetres with a standard deviation of 5 centimetres.

1. Work out the gap between the means.
2. Work out the standard error of the gap, adding the variance of each mean and taking the root.
3. Work out the t statistic, and say in words whether a value of that size is strong or weak evidence.
:::

::: exercise exr:f4-11-which-form {level=1 kind=context}
A colleague always pools the two spreads into one before working out the t statistic.

1. Say what the pooled form assumes about the two groups.
2. Give a biological reason the assumption often fails.
3. Say which form you would use as a rule, and why.
:::

::: exercise exr:f4-11-df-and-tails {level=1 kind=context}
Two t tests give the same t statistic of 2.5. The first rests on 4 degrees of freedom, the second on 40.

1. Which test gives the smaller p value, and why?
2. Say what the degrees of freedom measure about the data behind the test.
3. Say what the t curve for 40 degrees of freedom is nearly the same as.
:::

::: exercise exr:f4-11-paired-or-not {level=2 kind=context}
For each study, say whether a paired t test or a two-group t test fits, and why.

1. Twenty mice are split at random, ten to a new feed and ten to the old.
2. Ten leaves are measured for their greenness before a spray and again on the same ten leaves after.
3. Fifteen pairs of littermate pigs are formed, and within each pair one is given a supplement at random.
:::

::: exercise exr:f4-11-compute-paired {level=2 kind=data}
A drug is tested on six patients, each measured before and after, and the within-patient changes in a blood marker are 0.4, 0.6, 0.5, 0.3, 0.7 and 0.5 units.

1. Work out the mean of the differences and their standard deviation.
2. Work out the standard error of the mean difference and the paired t statistic.
3. Give the degrees of freedom, and say whether the change looks real.
:::

::: exercise exr:f4-11-interval {level=2 kind=data}
A two-group comparison gives a gap of 6 centimetres with a standard error of the gap of 2.25 centimetres, on 22 degrees of freedom, for which the multiplier for a 95 per cent interval is about 2.07.

1. Work out the 95 per cent confidence interval of the gap.
2. Say whether the interval includes zero, and what that means for the test.
3. Say what the interval tells a reader that a bare p value does not.
:::

::: exercise exr:f4-11-pairing-gain {level=2 kind=data}
Five people have their resting heart rate measured before and after a month of training. Before: 140, 162, 151, 138, 155. After: 146, 170, 158, 142, 161 beats a minute.

1. Work out the five within-person changes and their mean.
2. Work out the paired t statistic, and note how tight the changes are.
3. The people differ a lot from each other, from 138 to 162 before. Explain in words why the paired test sees the change while a two-group test of the before and after columns would not.
:::

::: exercise exr:f4-11-design {level=3 kind=context}
You want to test whether a fertiliser raises the yield of a tomato variety. You have twenty plots of land, and the plots near the greenhouse are warmer than those near the fence.

1. Describe a two-group design and say what the warmth of the plots does to its noise.
2. Describe a paired design that uses the warmth as the thing to match on, and say how you would form and split the pairs.
3. Say which design you expect to catch a small effect more surely, and tie your answer to the blocking of Chapter 3.
:::

::: exercise exr:f4-11-permutation-link {level=3 kind=context}
A two-group study has seven units in each group, and one group holds a single far value that drags its mean and swells its spread.

1. Say why the t test may mislead here, naming the part of the t statistic the far value harms.
2. Describe how the permutation test of Chapter 9 would answer the same question without the t curve.
3. Say which test you would trust more for these data, and why.
:::
