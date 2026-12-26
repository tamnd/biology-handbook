---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each one, ask: how many tests am I running, which two spreads am I comparing, and what would the answer look like if the groups were in truth alike?

::: exercise exr:f4-13-count-pairs {level=1 kind=computation}
Use the rule that $k$ groups make $k(k-1)/2$ pairs.

1. How many pairs do three groups make?
2. How many pairs do five groups make?
3. How many pairs do eight groups make?
:::

::: exercise exr:f4-13-count-df {level=1 kind=computation}
A study has $k$ groups and $n$ measurements in all. Give the between-group degrees of freedom $k - 1$, the within-group degrees of freedom $n - k$, and their sum.

1. Four groups, five in each.
2. Three groups, ten in each.
3. Six groups, four in each.
:::

::: exercise exr:f4-13-mean-square {level=1 kind=computation}
An analysis of variance gives a between-group sum of squares of 120 on 3 degrees of freedom and a within-group sum of squares of 80 on 16 degrees of freedom.

1. Work out the between-group mean square.
2. Work out the within-group mean square.
3. Work out the F statistic as the ratio of the two.
:::

::: exercise exr:f4-13-read-f-values {level=1 kind=context}
Three studies report F statistics of 0.9, 4.0 and 30.0, each on the same degrees of freedom.

1. Which value is closest to what you expect when the groups are in truth alike, and why?
2. Which value gives the strongest sign that the groups differ?
3. Say in one sentence why an F below one is no evidence of a difference.
:::

::: exercise exr:f4-13-which-is-bigger {level=1 kind=data}
A strip plot shows three groups of six plants each. The three group means sit at 10, 11 and 10.5 centimetres. Within each group the plants run across about 6 centimetres.

1. Name the between-group spread and the within-group spread in this picture.
2. Say which of the two is larger.
3. Guess whether the F statistic will be near one or well above one, and say why.
:::

::: exercise exr:f4-13-false-alarm-four {level=2 kind=computation}
Each test is quiet, that is, calls no difference, with chance $0.95$ when the groups are alike, and the tests are separate.

1. Work out the chance that all six tests on four alike groups are quiet, as $0.95^6$.
2. Work out the chance that at least one of the six cries difference.
3. Repeat for the three tests among three groups, and say how the risk changes with fewer groups.
:::

::: exercise exr:f4-13-bonferroni-level {level=2 kind=computation}
The Bonferroni correction divides the level of each test by the number of comparisons, so that the whole set keeps a five in a hundred risk.

1. Give the corrected level for 5 comparisons.
2. Give the corrected level for 10 comparisons.
3. Say what the shrinking level does to the chance of missing a real difference.
:::

::: exercise exr:f4-13-full-anova {level=2 kind=data}
Three groups of four plants give these heights in centimetres. Group 1: 4, 5, 6, 5. Group 2: 7, 8, 9, 8. Group 3: 10, 11, 12, 11.

1. Find the three group means and the grand mean.
2. Work out the within-group sum of squares and the between-group sum of squares.
3. Divide each by its degrees of freedom and give the F statistic.
:::

::: exercise exr:f4-13-interpret-report {level=2 kind=context}
A paper writes: the four diets differed in mean mass gain, F of 8.5 on 3 and 36 degrees of freedom, p below 0.001.

1. How many groups and how many animals in all does that line imply?
2. Say in plain words what the result does tell the reader.
3. Say what the result does not tell the reader, and what the authors should do next.
:::

::: exercise exr:f4-13-why-within-yardstick {level=2 kind=context}
The within-group spread is the yardstick against which the between-group spread is judged.

1. Explain why the within-group spread stands for the variation you expect with no treatment effect.
2. Explain why a treatment that works lifts the between-group spread but leaves the within-group spread unchanged.
3. Say what would happen to the F statistic if the within-group spread were large next to the gaps between the means.
:::

::: exercise exr:f4-13-estimate-year {level=2 kind=estimation}
A laboratory runs many separate tests over a year, each at the usual five in a hundred level, on comparisons where nothing real is going on.

1. Estimate how many such tests it takes before a false alarm is more likely than not, using $0.95$ raised to a power.
2. Estimate the chance of at least one false alarm in a year of 40 such tests.
3. Say in one sentence what this means for a laboratory that tests many things and reports only the ones that came out significant.
:::

::: exercise exr:f4-13-plan-comparisons {level=3 kind=context}
You are to design a trial of a control and three new feeds on seedling growth, and your one aim is to find out which feeds beat the control.

1. Write the comparisons you would plan before the experiment, and say how many there are.
2. Say why you would run one analysis of variance first, before any of those comparisons.
3. Say how you would correct the planned comparisons for their number, and why fewer planned comparisons leave more power to see a real effect.
:::

::: exercise exr:f4-13-critique {level=3 kind=context}
Find a report, a textbook passage or a paper that compares three or more groups by running a t test on every pair.

1. Count the pairs tested and work out the chance of at least one false alarm if the groups were alike.
2. Say what single test the authors should have run first, and what it would have told them.
3. Describe how you would rewrite the analysis: the one overall test, then the planned comparisons with a correction.
:::

::: exercise exr:f4-13-df-add-up {level=3 kind=derivation}
Show that the between-group and within-group degrees of freedom always add to the degrees of freedom of the whole pooled sample.

1. Write the between-group count and the within-group count in terms of the number of groups $k$ and the total number of measurements $n$.
2. Add the two counts and simplify.
3. Say in words why the total of a pooled sample of $n$ measurements has $n - 1$ degrees of freedom, and check your sum against it.
:::

::: exercise exr:f4-13-own-data {level=3 kind=data}
Gather a small set of measurements of your own across three or four groups: the mass of coins of three dates, the length of leaves from three trees, or the time for water to drain from three funnels, with at least four in each group.

1. Draw a strip plot of all the groups on one scale and say whether the between-group spread looks large next to the within-group spread.
2. Work out the group means, the grand mean, the two sums of squares, the two mean squares and the F statistic.
3. Count the two degrees of freedom, and write one or two sentences on whether the groups seem to differ by more than within-group variation can explain.
:::
