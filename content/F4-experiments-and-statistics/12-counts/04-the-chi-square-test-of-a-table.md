---
title: The chi-square test of a table
---

The drug trial left you with two sets of counts over the same four cells: the observed counts 45, 5, 30, 20, and the counts expected under no link, 37.5, 12.5, 37.5, 12.5. The gap between them is what tells a real link from a chance wobble. You weigh that gap with the statistic from @sec:against-an-expected-share, the chi-square statistic, run cell by cell across the table. Using it to test a contingency table for a link is the chi-square test of a table.

The recipe is the one you have. For each of the four cells, take the gap between the observed and the expected count, square it, and divide by the expected count. Then add the four terms. Nothing new is added; the only change from the goodness-of-fit test is that the groups are now the cells of a table and the expected counts come from the margins. @fig:f4-12-chi-square-idea shows the sum, cell by cell, and where the total falls on the curve.

::: figure fig:f4-12-chi-square-idea {fig=f4-12-chi-square-idea width=0.9 alt="A diagram of the chi-square sum for the drug trial. Four small blocks sit in a row, one per table cell. Each block shows the observed count, the expected count and the gap between them, and the term it contributes stands below it. The blocks read: forty-five against thirty-seven point five gives one point five, five against twelve point five gives four point five, thirty against thirty-seven point five gives one point five, twenty against twelve point five gives four point five. A plus sign sits between the terms and an equals sign at the end, where the four terms add to twelve. Below, the chi-square curve for one degree of freedom falls steeply from the left and lies on the axis long before twelve. A mark stands at twelve, far out in the tail, and the area beyond it, too thin to see, is labelled p below zero point zero zero one."}
The chi-square statistic for the table, cell by cell. Each cell gives one squared gap over its expected count. The four terms, 1.5, 4.5, 1.5 and 4.5, add to 12. On the chi-square curve for one degree of freedom, a value of 12 sits far out in the tail, so the p value is tiny.
:::

::: example ex:f4-12-table-chi-square (The chi-square for the drug trial)
The observed counts are 45, 5, 30, 20 and the expected counts are 37.5, 12.5, 37.5, 12.5. Each gap has size 7.5. The chi-square statistic is
$$ \chi^2 = \frac{(45 - 37.5)^2}{37.5} + \frac{(5 - 12.5)^2}{12.5} + \frac{(30 - 37.5)^2}{37.5} + \frac{(20 - 12.5)^2}{12.5}. $$
Each squared gap is $7.5^2 = 56.25$, so the terms are $56.25 / 37.5 = 1.5$, $56.25 / 12.5 = 4.5$, $1.5$ again and $4.5$ again. They add to
$$ \chi^2 = 1.5 + 4.5 + 1.5 + 4.5 = 12.0. $$
:::

To read a p value you need the degrees of freedom of the table. For the goodness-of-fit test they were the number of groups minus one. A table has two margins to hold, not one, so the count is a product. The degrees of freedom of a contingency table are the number of rows minus one, times the number of columns minus one.

::: definition def:f4-12-table-df (The degrees of freedom of a table)
For a contingency table, the degrees of freedom are
$$ (\text{rows} - 1) \times (\text{columns} - 1). $$ {#eq:f4-12-table-df}
The reason is that the margins are fixed by the data. Once the row totals and column totals are set, you are free to choose the counts in all but the last row and the last column; the rest are then forced to keep the margins. A two by two table has $(2 - 1) \times (2 - 1) = 1$ degree of freedom.
:::

With one degree of freedom, the chi-square curve is the same one the goodness-of-fit test read, so the 3.84 mark still stands for a p value of 0.05. The drug trial gives $\chi^2 = 12.0$, far above 3.84. The chance of a gap this large, were treatment and survival not linked, is below 0.001. So the treatment and survival are linked: the drug changed the survival share by more than chance by itself would explain. The reading is the one from Chapter 10. A large statistic sits far out in the tail of its curve, the tail area is the p value, and a tiny p value says the no-link story does not hold.

Hold on to what the test does and does not say. A small p value says the two groupings are linked, that survival and treatment go together. It does not say the drug caused the survival, and it does not say how large the effect is. Cause comes from the design, the fair test of the earlier chapters, not from the table. Size comes from the shares themselves: 0.90 survival treated against 0.60 untreated. Report the shares and their gap alongside the test, as you reported an effect size with a p value in Chapter 10. The test tells you the link is there; the shares tell you how much it matters.

::: check chk:f4-12-table
A table of 200 plants crosses leaf shape, broad or narrow, with a disease, infected or clear. The observed counts give a chi-square statistic of 2.9. How many degrees of freedom does a two by two table have? Is 2.9 above or below the 3.84 mark, and what does that say about a link between leaf shape and the disease?
:::

The chi-square test, whether against a fixed share or across a table, rests on one quiet assumption: that the expected counts are not too small. When a cell expects only a handful, the chi-square curve no longer matches the true chances, and the p value it gives is wrong. The last section says how small is too small, and what to use instead.
