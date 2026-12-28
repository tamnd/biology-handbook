---
title: Against an expected share
---

A rule of inheritance says a cross should give three purple flowers for each white one. You grow 160 plants and count 118 purple and 42 white. The rule predicts 120 purple and 40 white. The counts miss the prediction by a little. A second cross might miss it by a lot. You need one number that says how far a whole set of counts sits from what a rule predicts, so that a small miss and a large one can be told apart. This section builds that number.

Start with one group. The rule predicts 120 purple; you saw 118. The gap is the observed count minus the expected count, $118 - 120 = -2$. Do the same for white: $42 - 40 = 2$. Each gap is a signed distance between what you saw and what the rule wants. The trouble is that the gaps across all groups add to zero, because both the observed counts and the expected counts sum to the same total. A plain sum of gaps hides every miss. You met this same cancelling with deviations from a mean in Chapter 7, and the cure is the same: square each gap before you add.

Squaring removes the sign and makes a large gap count for much more than a small one. But a squared gap on its own does not say enough. A gap of 12 against an expected 40 is a large miss, since it is nearly a third of what was expected. The same gap of 12 against an expected 400 is a small miss. So divide each squared gap by the count that was expected there. That turns the gap into a share of the expectation, and puts every group on the same footing whatever its size. Add these scaled squared gaps across all groups, and you have the chi-square statistic.

::: definition def:f4-12-chi-square (The chi-square statistic)
For counts sorted into groups, let $O$ be the observed count in a group and $E$ the count expected there under the rule being tested. The chi-square statistic is
$$ \chi^2 = \sum \frac{(O - E)^2}{E}, $$ {#eq:f4-12-chi-square}
the sum running over all groups. Each term is a squared gap between observed and expected, divided by the expected count. The statistic is zero when every observed count lands on its expectation, and it grows as the counts drift away from the rule.
:::

The shape of the statistic rewards a close reading. The square in the top means a group that sits far from its expectation adds a large term, while a group near its expectation adds almost nothing. The expected count in the bottom means a fixed gap weighs more where little was expected and less where much was expected, so a miss of 12 out of 40 is not drowned by a miss of 12 out of 400. Every term is zero or positive, so the statistic never falls as you add groups. A larger $\chi^2$ always means counts that sit further from the rule.

Using $\chi^2$ to test counts against an expected share is the goodness-of-fit test: it asks how well the observed counts fit a share fixed in advance, such as the three to one of a genetic cross. The test is the count twin of the tests in the earlier chapters. You have a statistic that measures a gap, and a question about chance: if the rule were true and the misses were chance by itself, how often would chance make a $\chi^2$ this large? That question has the answer you met in Chapter 10, a p value.

::: definition def:f4-12-goodness-of-fit (The goodness-of-fit test)
A goodness-of-fit test compares a set of observed counts against a set of counts expected from a share fixed in advance. It measures the gap with the chi-square statistic of @eq:f4-12-chi-square and reads that statistic as a p value: the chance, were the share correct, of a gap at least this large. A small p value says the counts do not fit the share.
:::

@fig:f4-12-observed-expected shows the comparison the statistic makes. Each group gives a bar for what was observed and a bar for what was expected, and the statistic adds up the squared gaps between the pairs, each scaled by the expected bar.

::: figure fig:f4-12-observed-expected {fig=f4-12-observed-expected width=0.9 alt="A paired bar chart for a pea cross with two groups, purple and white. In the purple group an observed bar of one hundred and eighteen stands beside an expected bar of one hundred and twenty, almost the same height. In the white group an observed bar of forty-two stands beside an expected bar of forty, again almost the same height. A small bracket marks each gap. Below, the chi-square sum is written out as the squared purple gap over one hundred and twenty plus the squared white gap over forty, adding to about zero point one three. A caption reads small gaps, small chi-square, the counts fit."}
Observed counts beside expected counts, group by group. The chi-square statistic squares each gap, divides by the expected count, and adds. Here both gaps are small, so the statistic is small and the counts fit the three to one share.
:::

To turn $\chi^2$ into a p value you need one more number, the degrees of freedom. For a goodness-of-fit test the degrees of freedom are the number of groups minus one. The minus one is there because the counts must add to a fixed total: once you know the count in every group but the last, the last is forced. With two groups, purple and white, there is one degree of freedom. The degrees of freedom set which chi-square curve to read the p value from, as the sample size set which curve to read in the earlier chapters.

With two groups the statistic comes from one count, because the other count is forced. That gives it a second reading, as a distance you already know. In the next statement $p$ is the expected share of the first group, not a p value.

::: proposition prop:f4-12-two-groups (Chi-square with two groups)
Sort $n$ units into two groups with the expected shares $p$ and $1 - p$, where $0 < p < 1$, and let $k$ units fall in the first group. Then
$$ \chi^2 = \left(\frac{k - np}{\sqrt{np(1-p)}}\right)^2. $$
:::

::: proof
The gap in the first group is $k - np$. The second group has the observed count $n - k$ and the expected count $n(1-p)$, so its gap is $-(k - np)$, with the same square. So $\chi^2 = (k - np)^2 \left(\frac{1}{np} + \frac{1}{n(1-p)}\right)$. The two fractions add to $\frac{1}{np(1-p)}$, because $(1 - p) + p = 1$.
:::

::: lean prop:f4-12-two-groups
:::

The root in the bottom is the standard deviation of the count when the units are independent and the rule is true. So with two groups, $\chi^2$ is the square of how many standard deviations the count sits from its expectation.

::: example ex:f4-12-pea-fit (A cross that fits the ratio)
A cross of 160 pea plants gives 118 purple and 42 white, against the three to one rule that predicts 120 purple and 40 white. The chi-square statistic is
$$ \chi^2 = \frac{(118 - 120)^2}{120} + \frac{(42 - 40)^2}{40} = \frac{4}{120} + \frac{4}{40} = 0.033 + 0.100 = 0.13. $$
There is one degree of freedom. A chi-square of 0.13 is small, and the chance of a gap at least this large, were the rule true, is above 0.7. The counts fit the three to one share. The small misses are the kind chance makes all the time.
:::

The opening cross of the chapter is the other case. There you saw 132 purple and 28 white, against the same prediction of 120 and 40. The gaps are $132 - 120 = 12$ and $28 - 40 = -12$, six times the gaps of the fitting cross.

::: example ex:f4-12-pea-misfit (The opening cross, tested)
The opening cross gives 132 purple and 28 white, against 120 and 40. The chi-square statistic is
$$ \chi^2 = \frac{(132 - 120)^2}{120} + \frac{(28 - 40)^2}{40} = \frac{144}{120} + \frac{144}{40} = 1.2 + 3.6 = 4.8. $$
With one degree of freedom, a chi-square above 3.84 falls below a p value of 0.05. Here $\chi^2 = 4.8$, so the chance of a gap this large under the three to one rule is below 0.05. The gap is larger than chance by itself would make with much regularity, and the three to one share is in doubt. Two crosses, one prediction, two verdicts: the statistic, not the eye, told them apart.
:::

::: check chk:f4-12-goodness-of-fit
A cross predicts a one to one split of two flower colours. Of 80 plants, 46 are one colour and 34 the other, so the rule predicts 40 and 40. Work out the chi-square statistic and say how many degrees of freedom the test has. Does the result sit above or below the 3.84 mark?
:::

The goodness-of-fit test weighs counts against a share you fixed in advance. The next question drops the fixed share. You have two groupings of the same individuals, such as a treatment and an outcome, and you ask whether they are linked. For that you lay the counts in a table, and work out the expectation from the data themselves.
