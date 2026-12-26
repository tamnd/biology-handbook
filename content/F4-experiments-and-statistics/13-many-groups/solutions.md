---
title: Solutions
---

## Are you ready?

::: answer chk:f4-13-ready
1. The variance measures how far the values spread around their mean. You take each value's deviation from the mean, square it, add the squares, and divide by one less than the count.
2. A small p value says the result would be rare if the groups were in truth alike, so it is evidence that they are not.
3. The t test weighs the difference between the two group means against the spread within the groups.
4. The chance of no head in two tosses is $0.95 \times 0.95 = 0.9025$, about 0.90.
5. $0.95 \times 0.95 = 0.9025$.
:::

## Check yourself

::: answer chk:f4-13-count-pairs
Five groups make $5 \times 4 / 2 = 10$ pairs, so there are ten tests to run if you test every pair.
:::

::: answer chk:f4-13-which-spread
The between-group spread is the scatter of the four group means, which run from 13 to 21. The within-group spread is the scatter of the plants inside a group, about 4 centimetres. The between-group spread is larger here.
:::

::: answer chk:f4-13-read-f
An F of 1.1 is near one, so the groups look no more spread than chance within-group variation would make them, and there is little sign of a real difference. An F of 9.0 is well above one, so the groups are further apart than within-group variation can explain, a strong sign they differ.
:::

::: answer chk:f4-13-count-df
With $k = 6$ and $n = 48$, the between-group count is $k - 1 = 5$ and the within-group count is $n - k = 42$. They add to $47$, which is $n - 1$, as they should.
:::

::: answer chk:f4-13-planned
The aim calls for three comparisons, each feed against the control. That is fewer than the six pairs of the four groups, because the comparisons among the three feeds are not what the study set out to ask.
:::

## Recall

::: answer chk:f4-13-recall
1. Each test carries its own chance of a false alarm, so across many tests the chance that at least one cries difference grows with the number of tests.
2. It splits the spread into a between-group part, the scatter of the group means around the grand mean, and a within-group part, the scatter of the measurements around their own group means.
3. The F statistic is the ratio of the between-group mean square to the within-group mean square. A value near one means the groups look no more spread than within-group variation would make them; a value well above one means they are further apart than within-group variation can explain.
4. The between-group count is one less than the number of groups, $k - 1$, and the within-group count is the total number of measurements less the number of groups, $n - k$.
5. A significant F says the groups are not all alike. It does not say which groups differ from which.
6. A planned comparison is a difference between groups named before you saw the data; a few planned comparisons keep the pile of false-alarm chances small and leave more power to see a real effect than testing every pair.
:::

## Problems

::: answer exr:f4-13-count-pairs
1. $3 \times 2 / 2 = 3$. 2. $5 \times 4 / 2 = 10$. 3. $8 \times 7 / 2 = 28$.
:::

::: solution exr:f4-13-count-pairs
Each pair is counted once by the rule $k(k-1)/2$. Three groups give $3 \times 2 / 2 = 3$ pairs, five groups give $5 \times 4 / 2 = 10$, and eight groups give $8 \times 7 / 2 = 28$. The count climbs faster than the number of groups, because each new group pairs with every group already there.
:::

::: answer exr:f4-13-count-df
1. $3$, $16$, sum $19$. 2. $2$, $27$, sum $29$. 3. $5$, $18$, sum $23$.
:::

::: solution exr:f4-13-count-df
The between-group count is $k - 1$ and the within-group count is $n - k$. For four groups of five, $n = 20$, so the counts are $4 - 1 = 3$ and $20 - 4 = 16$, which add to $19 = n - 1$. For three groups of ten, $n = 30$, the counts are $2$ and $27$, which add to $29$. For six groups of four, $n = 24$, the counts are $5$ and $18$, which add to $23$.
:::

::: answer exr:f4-13-mean-square
The between-group mean square is $120 / 3 = 40$, the within-group mean square is $80 / 16 = 5$, and the F statistic is $40 / 5 = 8$.
:::

::: solution exr:f4-13-mean-square
A mean square is a sum of squares over its degrees of freedom. The between-group mean square is $120 / 3 = 40$ and the within-group mean square is $80 / 16 = 5$. The F statistic is their ratio, $40 / 5 = 8$, well above one, so the groups look further apart than within-group variation explains.
:::

::: answer exr:f4-13-read-f-values
1. The value 0.9 is closest to one, which is what you expect with no real difference. 2. The value 30.0 gives the strongest sign of a difference. 3. An F below one means the between-group spread is smaller than the within-group spread, which is no evidence at all of a difference.
:::

::: solution exr:f4-13-read-f-values
1. With no treatment effect the two spreads are about equal, so F is about one; 0.9 is the value closest to that. 2. The larger F sits further out in the right tail, so 30.0 is the strongest sign that the groups differ. 3. An F below one says the group means are even closer together than within-group variation on its own would scatter them, so there is nothing there to call a difference.
:::

::: answer exr:f4-13-which-is-bigger
1. The between-group spread is the scatter of the three means, 10, 11 and 10.5; the within-group spread is the scatter inside a group, about 6 centimetres. 2. The within-group spread is the larger. 3. The F statistic will be near one, because the means sit within the width of the within-group scatter.
:::

::: solution exr:f4-13-which-is-bigger
The three means run across only 1 centimetre, from 10 to 11, while the plants inside each group run across about 6 centimetres. So the within-group spread is much the larger. The F statistic weighs the between-group spread against the within-group spread, and here the first is small next to the second, so F is near one and the groups show no sign of differing.
:::

::: answer exr:f4-13-false-alarm-four
1. $0.95^6 = 0.74$. 2. $1 - 0.74 = 0.26$, about one in four. 3. For three tests, $0.95^3 = 0.86$, so the risk of at least one false alarm is $1 - 0.86 = 0.14$, lower than with six tests.
:::

::: solution exr:f4-13-false-alarm-four
Each test is quiet with chance 0.95 and the tests are separate, so all six are quiet with chance $0.95^6 = 0.74$, and at least one cries difference with chance $1 - 0.74 = 0.26$. Among three groups there are only three pairs, so all three are quiet with chance $0.95^3 = 0.86$ and the risk of a false alarm is $1 - 0.86 = 0.14$. Fewer groups mean fewer pairs and a smaller pile of chances, so the risk falls.
:::

::: answer exr:f4-13-bonferroni-level
1. $0.05 / 5 = 0.01$. 2. $0.05 / 10 = 0.005$. 3. The lower the level, the harder a real difference has to work to be called, so the chance of missing one rises.
:::

::: solution exr:f4-13-bonferroni-level
The Bonferroni correction tests each comparison at the whole level divided by the number of comparisons. For five comparisons that is $0.05 / 5 = 0.01$, and for ten it is $0.05 / 10 = 0.005$. Each test is now stricter, so the set keeps its five in a hundred risk, but a true gap must clear a higher bar, which raises the chance that a real difference goes uncalled.
:::

::: answer exr:f4-13-full-anova
The means are 5, 8 and 11, and the grand mean is 8. The within-group sum of squares is 6 and the between-group sum of squares is 72. Dividing by the degrees of freedom gives a within-group mean square of $6 / 9 = 0.67$ and a between-group mean square of $72 / 2 = 36$, so the F statistic is about $36 / 0.67 = 54$.
:::

::: solution exr:f4-13-full-anova
Group 1 has mean 5, group 2 mean 8, group 3 mean 11, and the grand mean of all twelve is 8. Within each group the four deviations are $-1, 0, 1, 0$, which square and add to 2 in each group, so the within-group sum of squares is $3 \times 2 = 6$ on $12 - 3 = 9$ degrees of freedom, a mean square of about 0.67. The group means deviate from the grand mean by $-3, 0$ and $3$, so the between-group sum of squares is $4 \times (9 + 0 + 9) = 72$ on $3 - 1 = 2$ degrees of freedom, a mean square of 36. The F statistic is $36 / 0.67 = 54$, far above one, so the three groups differ by much more than within-group variation can explain.
:::

::: answer exr:f4-13-interpret-report
1. The between count of 3 means four groups, and the within count of 36 means $36 + 4 = 40$ animals, ten in each. 2. The four diets are not all alike in mean mass gain. 3. It does not say which diets differ; the authors should run the comparisons they planned, with a correction for their number.
:::

::: solution exr:f4-13-interpret-report
The first degree of freedom is $k - 1 = 3$, so there were four diets, and the second is $n - k = 36$, so $n = 40$ animals, ten to a diet. The small p value says the four diets are not all alike in mean mass gain. It stops there: it does not say whether every diet differs from every other, or which one gained most. To find that, the authors go on to the comparisons the study was planned to make, each tested at a corrected level so the set keeps its overall risk.
:::

::: answer exr:f4-13-why-within-yardstick
1. The within-group spread is the variation among units given the same treatment, which is what remains with no treatment effect. 2. A treatment shifts whole groups up or down without changing how the units of one group differ among themselves. 3. If the within-group spread were large next to the gaps between the means, the F statistic would be near one, so the groups would show no sign of differing.
:::

::: solution exr:f4-13-why-within-yardstick
1. Units in one group all got the same treatment, so their scatter is the plain biological variation that is there whatever the treatment does, which makes it the right yardstick for ordinary variation. 2. A treatment that works lifts or lowers a whole group, which moves the group mean and so the between-group spread, but it does not change how the units within that group vary around their own mean. 3. The F statistic is the between-group spread over the within-group spread, so a large within-group spread in the bottom of the ratio drives F toward one, and the test finds no difference even when the means are a little apart.
:::

::: answer exr:f4-13-estimate-year
1. $0.95^{14} = 0.49$, a little under a half, so about 14 tests. 2. $1 - 0.95^{40} = 0.87$, about nine in ten. 3. A laboratory that runs many tests and reports only the significant ones will fill its reports with false alarms.
:::

::: solution exr:f4-13-estimate-year
1. All tests are quiet with chance $0.95$ raised to the number of tests, and a false alarm is more likely than not once that drops below a half. Since $0.95^{13} = 0.51$ and $0.95^{14} = 0.49$, it takes about 14 tests. 2. For 40 tests, all quiet has chance $0.95^{40} = 0.13$, so at least one false alarm has chance $1 - 0.13 = 0.87$, about nine in ten. 3. Over a year of many tests a false alarm is near certain, so a laboratory that keeps only the significant results reports mostly noise unless it corrects for how many tests it ran.
:::

::: hint exr:f4-13-plan-comparisons
List only the comparisons your aim names: each feed against the control. Count them, then ask why an overall analysis of variance comes first, and how dividing the level by the number of planned comparisons keeps the set honest without the heavy loss of power that testing all pairs would bring.
:::

::: answer exr:f4-13-plan-comparisons
A good plan names the three comparisons of each feed against the control, runs one analysis of variance first to ask whether the four groups differ at all, and only on a significant result tests the three planned comparisons, each at a level divided by three. It explains that three planned comparisons lose far less power than all six pairs, because a gentler correction leaves a lower bar for a real effect to clear.
:::

::: hint exr:f4-13-critique
Count the groups and the pairs tested, and work out $1 - 0.95$ raised to the number of pairs to get the chance of at least one false alarm. Then set against that the single overall test the authors skipped, and the planned comparisons with a correction that should have followed it.
:::

::: answer exr:f4-13-critique
A strong critique counts the pairs, gives the climbed false-alarm chance for that many tests, names analysis of variance as the one overall test that should have come first, and lays out the rewrite: one analysis of variance to ask whether the groups differ at all, then only the planned comparisons, each at a corrected level, in place of the full web of t tests.
:::

::: hint exr:f4-13-df-add-up
Write the between-group count as $k - 1$ and the within-group count as $n - k$, add them, and watch the $k$ terms cancel. Then recall that a pooled sample of $n$ measurements loses one degree of freedom to its own grand mean.
:::

::: answer exr:f4-13-df-add-up
The between-group count is $k - 1$ and the within-group count is $n - k$. Their sum is $(k - 1) + (n - k) = n - 1$, with the $k$ terms cancelling. A pooled sample of $n$ measurements has $n - 1$ degrees of freedom, because fixing the one grand mean uses up one of the $n$, so the two parts of the analysis account for the whole.
:::

::: hint exr:f4-13-own-data
Choose a scale that runs a little below your smallest value and a little above your largest, and plot every point. Work out each group mean, then the grand mean, then the within-group and between-group sums of squares, divide each by its degrees of freedom, and take the ratio. Compare the F you get against one.
:::

::: answer exr:f4-13-own-data
A good write-up shows a strip plot of all the groups on one scale, the group means and grand mean, the two sums of squares, the two mean squares and the F statistic, with the between-group and within-group degrees of freedom. It ends with a sentence on whether F is near one, in which case the groups show no sign of differing, or well above one, in which case they differ by more than within-group variation can explain.
:::
