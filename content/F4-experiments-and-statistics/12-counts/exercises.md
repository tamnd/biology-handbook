---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each one, ask: what did I observe, what would no effect give, and how large is the gap against chance?

::: exercise exr:f4-12-proportion-se {level=1 kind=computation}
Of 250 flies, 90 carry a wing marker.

1. Work out the sample proportion that carry the marker.
2. Work out its standard error.
3. Give a rough 95 percent interval, two standard errors each way.
:::

::: exercise exr:f4-12-ratio-chi {level=1 kind=computation}
A cross predicts a one to one split of tall and short plants. Of 100 plants, 58 are tall and 42 are short, so the rule predicts 50 and 50.

1. Work out the chi-square statistic.
2. Say how many degrees of freedom the test has.
3. Say whether the statistic sits above or below the 3.84 mark, and what that means for the one to one rule.
:::

::: exercise exr:f4-12-read-table {level=1 kind=data}
Seeds are sown treated and untreated, and each either germinates or does not. The treated row holds 80 germinated and 20 not; the untreated row holds 60 germinated and 40 not.

1. Give the two row totals, the two column totals and the grand total.
2. Give the share that germinated in each row.
3. Say in one sentence whether the two shares hint at a link.
:::

::: exercise exr:f4-12-expected-cell {level=1 kind=computation}
Use the table of @exr:f4-12-read-table, with row totals 100 and 100, column totals 140 germinated and 60 not, and a grand total of 200.

1. Work out the count expected in the treated and germinated cell if sowing and germination are not linked.
2. Work out the expected count for the treated and not germinated cell.
3. Check that your two expected counts add to the treated row total.
:::

::: exercise exr:f4-12-spot-small {level=1 kind=context}
A two by two table has row totals 10 and 10 and column totals 17 and 3, with a grand total of 20.

1. Work out the expected count for each cell in the column of total 3.
2. Say whether the chi-square test is safe here.
3. Name the test to use instead, and say why.
:::

::: exercise exr:f4-12-dihybrid {level=2 kind=computation}
A dihybrid cross predicts a nine to three to three to one split across four groups. Of 160 plants the rule predicts 90, 30, 30 and 10, and the counts come out 88, 34, 28 and 10.

1. Work out the chi-square statistic, term by term.
2. Say how many degrees of freedom the test has.
3. The 0.05 mark for three degrees of freedom is 7.81. Say whether the counts fit the nine to three to three to one rule.
:::

::: exercise exr:f4-12-drug-table {level=2 kind=computation}
A vaccine trial gives this two by two table. Vaccinated animals: 20 infected, 80 clear. Unvaccinated animals: 40 infected, 60 clear.

1. Work out the row totals, the column totals and the grand total.
2. Work out the four expected counts under no link, and the chi-square statistic.
3. With one degree of freedom and the 3.84 mark, say whether the vaccine is linked to infection, and give the infection share in each arm.
:::

::: exercise exr:f4-12-sample-size {level=2 kind=estimation}
A share is near one half, so its standard error is about $\sqrt{0.25 / n}$.

1. Estimate the sample size needed for a standard error near 0.05.
2. Estimate the sample size needed for a standard error near 0.025.
3. Say what the two answers show about how fast the standard error falls as the sample grows.
:::

::: exercise exr:f4-12-se-shape {level=2 kind=derivation}
The top of the standard error of a proportion is $\hat{p}(1 - \hat{p})$.

1. Work out $\hat{p}(1 - \hat{p})$ at $\hat{p} = 0.1$, at $0.3$ and at $0.5$.
2. Say where the value is largest, and argue from the shape why a share near one half is the most uncertain.
3. Say what happens to the standard error as the share nears 0 or 1, and why that fits the idea of a count.
:::

::: exercise exr:f4-12-link-not-cause {level=2 kind=context}
A survey of 1000 people finds that coffee drinking and a certain illness are linked, with a chi-square statistic far past the 0.05 mark.

1. Say what the small p value does tell you about coffee and the illness.
2. Say what it does not tell you, and name one reason the two could be linked without one causing the other.
3. Say what kind of study would be needed to test whether coffee causes the illness, drawing on the fair test of the earlier chapters.
:::

::: exercise exr:f4-12-germination-compare {level=2 kind=data}
Two seed lots are each tested with 200 seeds. Lot A gives 180 germinated, lot B gives 160.

1. Work out the share and standard error for each lot.
2. Give a rough interval of two standard errors each way for each lot.
3. Say whether the two intervals overlap, and what that suggests about a difference between the lots.
:::

::: exercise exr:f4-12-three-by-two {level=2 kind=computation}
Beetles from three habitats are each dark or light. The row totals are 120, 100 and 80 beetles; the column totals are 180 dark and 120 light; the grand total is 300.

1. Say how many degrees of freedom a three by two table has.
2. Work out the count expected in the first habitat and dark cell under no link.
3. Work out the expected count for the first habitat and light cell, and check the two add to the first row total.
:::

::: exercise exr:f4-12-collect {level=3 kind=data}
Collect a set of counts of your own: the landing side of 60 tossed coins, the handedness of 40 people, or the first digit of 50 house numbers in a street.

1. State the share you would expect in each group if nothing of interest were going on, and the counts that share predicts.
2. Record your observed counts and work out the chi-square statistic against the expected counts.
3. Give the degrees of freedom, compare the statistic with the right 0.05 mark, and write two or three sentences on whether your counts fit the expected share.
:::

::: exercise exr:f4-12-critique {level=3 kind=context}
Find a paper, a news story or a textbook that reports a chi-square test or a contingency table.

1. Say what two groupings the table crosses, and what a link between them would mean.
2. Report the sample size and, if given, the expected counts, and say whether the chi-square test was safe or whether the exact test was needed.
3. Say whether the writers kept the link apart from a cause, and whether they gave the shares alongside the test so a reader could judge the size of the effect.
:::

::: exercise exr:f4-12-df-reason {level=3 kind=derivation}
A two by two table has its four margins fixed: both row totals and both column totals.

1. Show that once you choose the count in one cell, the other three are forced by the margins.
2. Use that to say why the table has one degree of freedom.
3. Extend the argument to a table with three rows and two columns, and say how many counts you are free to choose there.
:::
