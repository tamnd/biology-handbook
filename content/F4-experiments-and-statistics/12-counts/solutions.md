---
title: Solutions
---

## Are you ready?

::: answer chk:f4-12-ready
1. Three red for each white means one white in every four beads, so the chance of white is one in four, 0.25.
2. Three purple for each white, out of 160, gives 120 purple and 40 white.
3. A p value is the chance, if the no-effect story were true, of a result at least as far from no effect as the one you saw. A small p value means chance by itself would rarely give a gap this large.
4. A table of 4 rows and 3 columns has $4 \times 3 = 12$ cells.
5. 35 of 50 is 35 divided by 50, which is 0.7, or the fraction 7 in 10.
:::

## Check yourself

::: answer chk:f4-12-proportion
The sample proportion is $\hat{p} = 36 / 400 = 0.09$. The standard error is $\sqrt{0.09 \times 0.91 / 400} = \sqrt{0.00020475} = 0.014$. A rough 95 percent interval is $0.09 \pm 2 \times 0.014$, from about 0.06 to 0.12. So about 6 to 12 of every 100 beetles carry the mark.
:::

::: answer chk:f4-12-goodness-of-fit
The expected counts are 40 and 40. The chi-square statistic is $(46 - 40)^2 / 40 + (34 - 40)^2 / 40 = 36/40 + 36/40 = 0.9 + 0.9 = 1.8$. With two groups there is one degree of freedom. A chi-square of 1.8 sits below the 3.84 mark, so the counts fit the one to one split and the gap is the kind chance makes.
:::

::: answer chk:f4-12-expected
The row total for males is 60, the column total for winged is 70, and the grand total is 100. The expected count of winged males under no link is $60 \times 70 / 100 = 42$. So if sex and wing form were not linked, you would expect 42 of the 60 males to be winged.
:::

::: answer chk:f4-12-table
A two by two table has $(2 - 1) \times (2 - 1) = 1$ degree of freedom. A chi-square of 2.9 sits below the 3.84 mark, so there is no evidence of a link between leaf shape and the disease: a gap this small is the kind chance makes when the two are not linked.
:::

::: answer chk:f4-12-small
The expected count for the cell in the row of 5 and the column of 2 is $5 \times 2 / 20 = 0.5$. That is far below 5, so the chi-square curve is not to be trusted for this table. Use the exact test, which counts the chances directly and needs no large counts.
:::

::: answer chk:f4-12-recall
1. A count has no scale to average, so there is no mean or standard deviation of values; individuals fall into groups, the summary is a share, and the spread of that share comes from the share and the sample size as a standard error.
2. The chi-square statistic is the sum, over all groups, of the squared gap between the observed and the expected count, each gap divided by the expected count. Each term measures how far one group sits from its expectation, scaled by how much was expected there.
3. Multiply the row total by the column total and divide by the grand total.
4. A goodness-of-fit test with four groups has $4 - 1 = 3$ degrees of freedom. A three by two table has $(3 - 1) \times (2 - 1) = 2$.
5. It says the two groupings are linked, that they go together more than chance by itself would give. It does not say that one caused the other, nor how large the effect is.
6. When any expected count falls below 5, so the chi-square curve no longer matches the true chances.
:::

## Problems

::: answer exr:f4-12-proportion-se
1. $\hat{p} = 90 / 250 = 0.36$. 2. $\mathrm{SE} = \sqrt{0.36 \times 0.64 / 250} = 0.030$. 3. The interval is $0.36 \pm 0.061$, from about 0.30 to 0.42.
:::

::: solution exr:f4-12-proportion-se
The share that carry the marker is $90 / 250 = 0.36$. The standard error is $\sqrt{0.36 \times 0.64 / 250} = \sqrt{0.2304 / 250} = \sqrt{0.00092160} = 0.030$. Two standard errors are $0.061$, so a rough 95 percent interval runs from $0.36 - 0.061 = 0.30$ to $0.36 + 0.061 = 0.42$. The true share of marked flies is likely between about 30 and 42 of every 100.
:::

::: answer exr:f4-12-ratio-chi
1. $\chi^2 = 2.56$. 2. One degree of freedom. 3. Below the 3.84 mark, so the counts fit the one to one rule.
:::

::: solution exr:f4-12-ratio-chi
The expected counts are 50 tall and 50 short. The chi-square statistic is $(58 - 50)^2 / 50 + (42 - 50)^2 / 50 = 64/50 + 64/50 = 1.28 + 1.28 = 2.56$. Two groups give one degree of freedom. A chi-square of 2.56 sits below 3.84, so the chance of a gap this large under the one to one rule is above 0.05, and the counts fit the rule.
:::

::: answer exr:f4-12-read-table
1. The row totals are 100 and 100, the column totals are 140 germinated and 60 not, and the grand total is 200. 2. The treated row germinated at $80 / 100 = 0.80$; the untreated row at $60 / 100 = 0.60$. 3. The two shares differ, 0.80 against 0.60, which hints at a link, though a test is needed to weigh it.
:::

::: solution exr:f4-12-read-table
Adding the treated row, $80 + 20 = 100$; the untreated row, $60 + 40 = 100$. Down the columns, $80 + 60 = 140$ germinated and $20 + 40 = 60$ not, and the grand total is $100 + 100 = 200$. The germination share is $80 / 100 = 0.80$ in the treated row and $60 / 100 = 0.60$ in the untreated row. The shares differ by 0.20, which hints at a link between sowing and germination, but a difference of that size could come from chance, so it needs the chi-square test before you trust it.
:::

::: answer exr:f4-12-expected-cell
1. $100 \times 140 / 200 = 70$. 2. $100 \times 60 / 200 = 30$. 3. $70 + 30 = 100$, the treated row total.
:::

::: solution exr:f4-12-expected-cell
The treated and germinated cell expects $(\text{row total}) \times (\text{column total}) / (\text{grand total}) = 100 \times 140 / 200 = 70$. The treated and not germinated cell expects $100 \times 60 / 200 = 30$. The two expected counts add to $70 + 30 = 100$, the treated row total, which they must, because the expected counts keep every margin.
:::

::: answer exr:f4-12-spot-small
1. Each cell in the column of total 3 expects $10 \times 3 / 20 = 1.5$. 2. No, the chi-square test is not safe. 3. Use the exact test, because an expected count below 5 makes the chi-square curve give a wrong p value.
:::

::: solution exr:f4-12-spot-small
The two cells in the column of total 3 each expect $10 \times 3 / 20 = 1.5$, well below the working limit of 5. The chi-square statistic reads its p value off a smooth curve that only matches the true chances when the counts are large, so with an expected count of 1.5 the curve would mislead. The exact test instead lists every table with these margins, gives each its probability under no link, and adds the probabilities of the tables at least as far from no link as the one seen, which needs no large counts.
:::

::: answer exr:f4-12-dihybrid
1. $\chi^2 = 4/90 + 16/30 + 4/30 + 0 = 0.71$. 2. Three degrees of freedom. 3. 0.71 is far below 7.81, so the counts fit the nine to three to three to one rule.
:::

::: solution exr:f4-12-dihybrid
Term by term against the expected 90, 30, 30 and 10: $(88 - 90)^2 / 90 = 4/90 = 0.044$; $(34 - 30)^2 / 30 = 16/30 = 0.533$; $(28 - 30)^2 / 30 = 4/30 = 0.133$; $(10 - 10)^2 / 10 = 0$. They add to $\chi^2 = 0.71$. Four groups give $4 - 1 = 3$ degrees of freedom. The 0.05 mark for three degrees of freedom is 7.81, and 0.71 sits far below it, so the chance of a gap this large under the rule is large and the counts fit the nine to three to three to one split.
:::

::: answer exr:f4-12-drug-table
1. Row totals 100 and 100; column totals 60 infected and 140 clear; grand total 200. 2. Each expected count is 30, 70, 30, 70, and $\chi^2 = 9.52$. 3. 9.52 is above 3.84, so the vaccine is linked to infection; the infection share is 0.20 vaccinated against 0.40 unvaccinated.
:::

::: solution exr:f4-12-drug-table
The row totals are $20 + 80 = 100$ and $40 + 60 = 100$; the column totals are $20 + 40 = 60$ infected and $80 + 60 = 140$ clear; the grand total is 200. The expected counts under no link are $100 \times 60 / 200 = 30$ infected and $100 \times 140 / 200 = 70$ clear in each row. The chi-square statistic is $(20 - 30)^2 / 30 + (80 - 70)^2 / 70 + (40 - 30)^2 / 30 + (60 - 70)^2 / 70 = 3.33 + 1.43 + 3.33 + 1.43 = 9.52$. With one degree of freedom that is well above 3.84, so the p value is below 0.05 and the vaccine is linked to infection. The infection share is $20 / 100 = 0.20$ in the vaccinated arm and $40 / 100 = 0.40$ in the unvaccinated arm, so report that halving alongside the test.
:::

::: answer exr:f4-12-sample-size
1. About 100 units. 2. About 400 units. 3. Halving the standard error needs about four times the sample, so the standard error falls with the square root of the sample size.
:::

::: solution exr:f4-12-sample-size
Set $\sqrt{0.25 / n} = 0.05$. Squaring gives $0.25 / n = 0.0025$, so $n = 0.25 / 0.0025 = 100$. For a standard error near 0.025, squaring gives $0.25 / n = 0.000625$, so $n = 400$. Cutting the standard error in half, from 0.05 to 0.025, took four times the sample, which is the square-root law you met for the standard error of a mean: the spread falls with the square root of $n$, so each further halving costs four times as many units.
:::

::: answer exr:f4-12-se-shape
1. $0.1 \times 0.9 = 0.09$; $0.3 \times 0.7 = 0.21$; $0.5 \times 0.5 = 0.25$. 2. Largest at 0.5, where the group splits most evenly, the least predictable case. 3. As the share nears 0 or 1 the product falls towards zero, so the standard error does too, because almost every unit falls the same way.
:::

::: solution exr:f4-12-se-shape
The product $\hat{p}(1 - \hat{p})$ is $0.09$ at $0.1$, $0.21$ at $0.3$ and $0.25$ at $0.5$. The product of a number and its complement is largest when the two are equal, at one half, by the symmetry of the two groups. A share near a half means the group splits most evenly, so a single unit is hardest to call in advance and the count varies most. As the share nears 0 or 1 the product falls to zero, so the standard error falls to zero, because almost every unit lands in the same group and there is little left to vary.
:::

::: answer exr:f4-12-link-not-cause
1. It says coffee drinking and the illness go together more than chance by itself would give, so the two are linked. 2. It does not say coffee causes the illness, nor how strong the tie is; a third factor that goes with coffee, such as smoking, could drive both. 3. A randomised controlled trial, which assigns coffee at random, would be needed to test cause.
:::

::: solution exr:f4-12-link-not-cause
A chi-square statistic far past the 0.05 mark says the gap between the observed counts and the counts expected under no link is larger than chance by itself would make, so coffee drinking and the illness are statistically linked. It stops there. It does not say coffee causes the illness, and it gives no size for the tie on its own. The link could arise with no cause at all if a third factor goes with both, such as smoking being more common among coffee drinkers and itself raising the illness; this is confounding. To test cause you need the fair test of the earlier chapters, a randomised controlled trial that assigns coffee at random so that no third factor leans one way, and then compares the illness counts.
:::

::: answer exr:f4-12-germination-compare
1. Lot A: $\hat{p} = 0.90$, $\mathrm{SE} = 0.021$. Lot B: $\hat{p} = 0.80$, $\mathrm{SE} = 0.028$. 2. Lot A runs from about 0.86 to 0.94; lot B from about 0.74 to 0.86. 3. The two intervals barely fail to overlap, which suggests a real difference between the lots, though the margin is slim.
:::

::: solution exr:f4-12-germination-compare
Lot A gives $\hat{p} = 180 / 200 = 0.90$, with $\mathrm{SE} = \sqrt{0.90 \times 0.10 / 200} = \sqrt{0.00045} = 0.021$. Lot B gives $\hat{p} = 160 / 200 = 0.80$, with $\mathrm{SE} = \sqrt{0.80 \times 0.20 / 200} = \sqrt{0.0008} = 0.028$. Two standard errors each way puts lot A from $0.90 - 0.042 = 0.858$ to $0.90 + 0.042 = 0.942$, and lot B from $0.80 - 0.057 = 0.743$ to $0.80 + 0.057 = 0.857$. Lot A's lower end, 0.858, sits a hair above lot B's upper end, 0.857, so the intervals barely fail to overlap. That suggests the two lots do differ in germination rate, but the margin is so slim that a formal test, such as the chi-square test of the two by two table of germinated against not, would be the honest next step.
:::

::: answer exr:f4-12-three-by-two
1. $(3 - 1) \times (2 - 1) = 2$ degrees of freedom. 2. $120 \times 180 / 300 = 72$. 3. $120 \times 120 / 300 = 48$, and $72 + 48 = 120$, the first row total.
:::

::: solution exr:f4-12-three-by-two
A three by two table has $(3 - 1) \times (2 - 1) = 2$ degrees of freedom. The first habitat and dark cell expects $(\text{row total}) \times (\text{column total}) / (\text{grand total}) = 120 \times 180 / 300 = 72$. The first habitat and light cell expects $120 \times 120 / 300 = 48$. The two add to $72 + 48 = 120$, the first row total, as they must, because the expected counts keep every margin whole.
:::

::: hint exr:f4-12-collect
For the expected share, use the share that chance by itself would give: a half for a tossed coin, and for first digits the share of numbers that start with each digit in your street. Multiply each expected share by your sample size to get the expected counts, then put observed and expected side by side and run $\chi^2 = \sum (O - E)^2 / E$. The degrees of freedom are the number of groups minus one.
:::

::: answer exr:f4-12-collect
A good write-up states the expected share for each group and the counts it predicts, records the observed counts, and works out the chi-square statistic term by term. It gives the degrees of freedom as the number of groups minus one, compares the statistic with the right 0.05 mark, and says whether the counts fit, with a sentence of caution if any expected count fell below 5, where the exact test is needed instead.
:::

::: hint exr:f4-12-critique
Read the table and its caption for the two groupings and the sample size. Add the margins and work out a few expected counts yourself; if any fall below 5, the chi-square test was the wrong tool. Watch for the writers turning a link into a cause, and for whether they gave the shares so a reader can judge the size.
:::

::: answer exr:f4-12-critique
A strong critique names the two groupings the table crosses and what a link would mean, reports the sample size and any expected counts, and says whether the chi-square test was safe or whether a thin cell called for the exact test. It checks whether the writers kept the link apart from a cause, and whether they reported the shares alongside the test so a reader could see how large the effect was, not only that it passed a threshold.
:::

::: hint exr:f4-12-df-reason
With both row totals and both column totals fixed, write one cell as an unknown and fill the other three from the margins by subtraction. Count how many cells you were free to set before the margins forced the rest.
:::

::: answer exr:f4-12-df-reason
Once both row totals and both column totals are fixed, choosing the count in one cell forces the other three: the rest of its row is the row total minus that cell, the rest of its column is the column total minus that cell, and the fourth cell follows from either remaining margin. So you were free to choose one count, which is why a two by two table has one degree of freedom. In a three by two table the same reasoning leaves you free to choose the counts in two cells, after which the margins force the other four, so it has two degrees of freedom, matching $(3 - 1) \times (2 - 1) = 2$.
:::
