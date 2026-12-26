---
title: When the counts are small
---

The chi-square statistic is a count of squared gaps, yet the curve you read the p value from is smooth. That curve is an approximation. It stands in for the true, jumpy chances of whole-number counts, and it stands in well when the counts are large. When the counts are small, the match breaks, and the p value from the curve is wrong, often too small, so the test sees a link that is not there. This section says when to distrust the curve and what to use instead.

The warning sign is a small expected count, not a small observed one. Recall from @sec:the-contingency-table that the expected counts come from the margins, and need not be whole numbers. The common rule is that no expected count should fall below 5. If every cell expects 5 or more, the chi-square curve is a safe guide. If any cell expects fewer than 5, treat the p value from the curve with doubt.

::: definition def:f4-12-small-counts (The rule for small counts)
The chi-square test leans on an approximation that holds when the counts are large. The working rule is that every expected count should be 5 or more. When an expected count falls below 5, the chi-square curve gives a p value that is not to be trusted, and an exact test should be used in its place.
:::

Why 5, and why the expected count? The chi-square curve is the limit the true distribution of the statistic approaches as the counts grow. Far from that limit, with a cell that expects only two or three, the real steps between possible counts are coarse, and the smooth curve cuts the corners. A cell may expect a fraction such as 1.2, which no single trial can ever show, yet the curve treats the statistic as though any value were reachable. The observed count can be large while the expected count is small; it is the expected count, the one the approximation is built around, that decides.

::: example ex:f4-12-small (A table too thin for the curve)
A pilot study treats 12 animals and leaves 8 untreated, and records survival. Three animals die in all, the rest live. The row totals are 12 and 8, the column totals are 17 lived and 3 died, the grand total is 20. The expected count for treated and died is
$$ E = \frac{12 \times 3}{20} = 1.8, $$
and for untreated and died, $8 \times 3 / 20 = 1.2$. Both sit below 5, so the chi-square curve is not to be trusted here. Whatever chi-square these counts give, the p value from the curve would mislead. The study needs the exact test.
:::

When a cell is too thin, the way out is to drop the curve and count the chances directly. The exact test does that. It lists every table that keeps the same margins as the one you saw, works out the probability of each under no link, and adds the probabilities of the tables as far from no link as yours, or further. That sum is the p value, with no curve and no approximation. The method is the one named after Fisher, who set it out in the 1930s, and it is the count twin of the permutation test of Chapter 9: both build the p value by listing the possible outcomes and counting, rather than reading a curve.

::: definition def:f4-12-exact-test (The exact test)
The exact test finds the p value of a contingency table by direct count. Holding the margins fixed, it lists every table that could arise, gives each its probability under no link, and adds the probabilities of all tables at least as far from no link as the one observed. It needs no large counts, because it reads no curve, so it is the test to use when an expected count falls below 5.
:::

The exact test asks more arithmetic than the chi-square test, enough that it was once reserved for the smallest tables and done by hand. Any statistics package now runs it in a moment, so the choice is simple. When every expected count is 5 or more, the chi-square test is quick and good. When a cell expects fewer than 5, reach for the exact test. For the thinnest tables, such as a two by two with single-figure margins, prefer the exact test whatever the counts, since it is right by construction and costs nothing extra.

::: check chk:f4-12-small
A two by two table has row totals 15 and 5 and column totals 18 and 2, with a grand total of 20. Work out the expected count for the cell in the row of 5 and the column of 2. Is it above or below 5, and which test should you use for this table?
:::

With that warning in place you have the whole method for counts. You summarise a count with a proportion and its standard error, you test a tally against a fixed share or test a table for a link with the chi-square statistic, you count the degrees of freedom to read the p value, and you swap in the exact test when a cell is too thin. The summary that follows gathers the pieces, and the exercises put them to work.
