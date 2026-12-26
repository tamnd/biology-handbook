---
title: Solutions
---

## Are you ready?

::: answer chk:f4-09-ready
1. The three numbers add to 69, so the mean is 69 divided by 3, which is 23.
2. There are twenty tickets and one is red, so the chance is 1 in 20, the fraction one twentieth.
3. There are twenty ways to choose three seedlings out of six.
4. You hand the split to a chance device so that no feature of a unit, known or unknown, sways which group it lands in. Chance breaks any link between a unit and its group, so the two groups are alike on average before the treatment.
5. The control group shows what would have happened without the treatment, so the difference between the treated group and the control group is the effect of the treatment and not of time, place or handling.
:::

## Check yourself

::: answer chk:f4-09-what-is-fixed
The six root lengths stay fixed, because under the claim the treatment made none of them. The tag on each seedling can change, because the deal of the labels is free. The gap between the two group means can change, because it depends on which roots carry which tag.
:::

::: answer chk:f4-09-compute-stat
The control roots 10, 12 and 14 have a mean of 12. The treated roots 15, 18 and 21 have a mean of 18. The difference of means, treated take away control, is 18 minus 12, which is 6 millimetres. The statistic is positive, so the treated group leads.
:::

::: answer chk:f4-09-mirror
The deal that gives plus 9 is the one with 20, 23 and 26 treated; the deal that gives minus 9 is the one with 11, 14 and 17 treated, that is, 20, 23 and 26 tagged control. Every deal is paired with the deal that swaps the two tags, and swapping the tags turns the difference of means into its opposite, so the two halves of the list mirror each other about zero.
:::

::: answer chk:f4-09-count-tail
With the real result at plus 7, the deals that give plus 7 or more are the one at plus 7 and the one at plus 9, so two deals in twenty, a one-sided p value of 0.10. The deals that give 7 or more in either direction are those two and their mirrors at minus 7 and minus 9, so four deals in twenty, a two-sided p value of 0.20.
:::

::: answer chk:f4-09-how-many
Draw about a hundred thousand shuffles. The wobble shrinks as the square root of the shuffle count, so to make it ten times smaller you need a hundred times as many shuffles, and a hundred times one thousand is a hundred thousand.
:::

::: answer chk:f4-09-recall
1. Under the claim the treatment made no measurement, so the labels changed no root; they are arbitrary, which lets you deal them out again across the fixed data and see what the split gives by chance.
2. A test statistic is a single number worked out from the data to stand for the feature you test. The difference of group means is fair for two groups because it is in the units of the measurement and is worked out the same way for the real data and every shuffle.
3. You shuffle the labels across the fixed measurements and work out the statistic for each shuffle; the collected values, with how often each comes up, are the null distribution, the picture of what chance produces on its own.
4. The p value is the share of shuffles at least as extreme as the real result. A one-sided count takes the deals that reach as far in one direction; a two-sided count takes the deals that reach as far in either direction.
5. You draw a large random sample of shuffles rather than list them all, and the share as extreme as the result estimates the p value. The number of shuffles sets how sharp the estimate is.
6. The smallest p value is 1 in 20, which is 0.05, because the widest gap three against three can give is reached by exactly one deal out of twenty, so no split can push the one-sided tail below that.
:::

## Problems

::: answer exr:f4-09-difference
1. The control mean is 10 and the treated mean is 16. 2. The difference is 16 minus 10, which is 6 millimetres. 3. It is a length, the amount by which the treated mean leads the control mean.
:::

::: solution exr:f4-09-difference
The control roots 8, 10 and 12 add to 30, so the control mean is 10 millimetres. The treated roots 14, 16 and 18 add to 48, so the treated mean is 16 millimetres. The difference of means, treated take away control, is 16 minus 10, which is 6 millimetres, a length telling you how far the treated mean sits above the control mean.
:::

::: answer exr:f4-09-count-deals
1. 20. 2. 70. 3. The count grows fast, so beyond a small sample you cannot list every deal by hand.
:::

::: solution exr:f4-09-count-deals
Choosing three of six to be treated gives twenty deals; choosing four of eight gives seventy. The count is the number of ways to choose the treated group from the pooled units, and it climbs steeply with the sample, so listing every deal is a hand job only for the smallest studies. For anything larger you sample the deals at random instead.
:::

::: answer exr:f4-09-what-is-free
1. Fixed: the pooled values are the measurements, which the labels do not touch. 2. Free: which units carry the treated tag is the thing the shuffle changes. 3. Free: the gap between the group means depends on the deal, so it changes from shuffle to shuffle.
:::

::: solution exr:f4-09-what-is-free
Under the claim that the treatment did nothing, each measurement belongs to its unit whatever the tag, so the pooled list of values is fixed. The deal of the labels is what the test varies, so which units are treated is free. The difference of the group means is worked out from which values carry which tag, so it changes with the deal; building the null distribution is nothing but watching that gap change across the deals.
:::

::: answer exr:f4-09-read-tail
1. One deal gives plus 6, so the one-sided p value is 1 in 20, which is 0.05. 2. One deal at plus 6 and one at minus 6, so the two-sided p value is 2 in 20, which is 0.10.
:::

::: solution exr:f4-09-read-tail
The real result, plus 6, is the widest gap in the tally, reached by one deal, so the one-sided share is one in twenty, 0.05. For the two-sided count add the mirror deal at minus 6, which is as far from zero in the other direction, giving two deals in twenty, 0.10. The two-sided value is twice the one-sided here because the null distribution is even about zero.
:::

::: answer exr:f4-09-small-null
1. The six treated pairs give differences of minus 6, minus 4, plus 2, minus 2, plus 4 and plus 6. 2. The tally is one deal each at minus 6, minus 4, minus 2, plus 2, plus 4 and plus 6. 3. The one-sided p value is 1 in 6, about 0.17; the two-sided p value is 2 in 6, about 0.33.
:::

::: solution exr:f4-09-small-null
The difference of means for a treated pair is its sum take away sixteen, since the four values total thirty-two. The pairs and differences are: 4 and 6 give minus 6; 4 and 8 give minus 4; 6 and 8 give minus 2; 4 and 14 give plus 2; 6 and 14 give plus 4; 8 and 14 give plus 6. So the null distribution has one deal at each of minus 6, minus 4, minus 2, plus 2, plus 4 and plus 6. The real pair, 8 and 14, gives plus 6, the widest gap, reached by one of the six deals, so the one-sided p value is one in six, about 0.17, and the two-sided p value adds the mirror at minus 6 for two in six, about 0.33. Two against two cannot give a one-sided p value below one in six.
:::

::: answer exr:f4-09-one-two-sided
1. One-sided: you test only whether it lowers blood pressure. 2. Two-sided: a change up or down is of interest. 3. One-sided: the claim is that the fertiliser lengthens roots.
:::

::: solution exr:f4-09-one-two-sided
The side follows the question, fixed before the data. The drug is tested for lowering blood pressure, so only the lowering tail counts: one-sided. The gene deletion could push bristle number up or down and either would matter, so both tails count: two-sided. The fertiliser is sold to lengthen roots, so the claim is one-directional and only the lengthening tail counts: one-sided. In each case you write the side down before the test so a reader can trust the number.
:::

::: answer exr:f4-09-shuffles-precision
1. About one million shuffles: cutting the wobble tenfold needs a hundred times as many. 2. Listing every deal counts the whole null distribution exactly, so there is nothing left to chance and no wobble.
:::

::: solution exr:f4-09-shuffles-precision
The wobble of the estimate shrinks as the square root of the shuffle count, so to make it ten times smaller, from two in a thousand to two in ten thousand, you draw a hundred times as many shuffles, about one million. When the sample is small enough to list every deal, the test counts the full null distribution with no sampling at all, so the p value is exact and the same every time; the wobble is the price of sampling the deals, and it is gone once you take them all.
:::

::: answer exr:f4-09-why-floor
1. Six deals, smallest one-sided p value 1 in 6, about 0.17. 2. Seventy deals, smallest one-sided p value 1 in 70, about 0.014. 3. The smallest p value a study can give is set by its number of deals, so a small experiment cannot carry strong evidence however the result falls.
:::

::: solution exr:f4-09-why-floor
Two against two has six deals, so the widest gap is reached by one of them and the smallest one-sided p value is one in six, about 0.17. Four against four has seventy deals, so the smallest one-sided p value is one in seventy, about 0.014, below the 0.05 line. The floor on the p value is one divided by the number of deals, which is set by the sample size, so a tiny study cannot produce a small p value no matter how cleanly the groups separate; you need more units to earn a finer tail.
:::

::: hint exr:f4-09-full-by-hand
The six values rise in steps of three, so every deal gives a whole-number difference and the null distribution is even about zero. Work out the treated total for each of the twenty deals, take away the control total, and divide by three. The observed treated group, 11, 17 and 20, is not the three longest roots, so the real result will not be the widest gap.
:::

::: answer exr:f4-09-full-by-hand
The observed treated mean is 16 and the control mean is 9, a difference of 7 millimetres. The null distribution runs from minus 9 to plus 9 in steps of two, with deal counts 1, 1, 2, 3, 3, 3, 3, 2, 1, 1 from minus 9 up to plus 9. The real result of plus 7 is reached by the deals at plus 7 and plus 9, two in twenty, so the one-sided p value is 0.10; the two-sided count adds the mirrors at minus 7 and minus 9 for four in twenty, 0.20. The treated group leads, but a one-sided p value of 0.10 is weak, and six seedlings cannot carry a firm claim; the result points the way and asks for a larger trial.
:::

::: hint exr:f4-09-your-own
Pick a comparison you can measure a handful of times in each group, and write the side down before you start. Pool all the measurements, then deal the two labels across them; if each group has three or four members you can list every deal, otherwise draw many random deals. Score the difference of means for each deal, count how many reach your real result, and keep the sample size in view when you read the p value.
:::

::: answer exr:f4-09-your-own
A good write-up states the question and the side before any data, shows the two small groups and their difference of means, and builds the null distribution by shuffling the labels, listing every deal for a small study. It gives the p value as the share of deals as extreme as the result, names the sample size, and says plainly what the number does and does not support, with the floor set by the number of deals kept in mind.
:::
