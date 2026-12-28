---
title: Summary
---

- Count data sort individuals into groups, so the summary is a count or a share, not a mean with a spread (@sec:a-count-is-not-a-measurement). A proportion is a count divided by its total (@def:f4-12-proportion), and it carries uncertainty like any sample result. Its standard error is $\sqrt{\hat{p}(1 - \hat{p}) / n}$ (@def:f4-12-proportion-se), largest near a half and falling as the sample grows, so report a share with a rough interval of two standard errors each way.
- To test counts against a share fixed in advance, measure the gap with the chi-square statistic, $\chi^2 = \sum (O - E)^2 / E$ (@def:f4-12-chi-square). Each term squares the gap between an observed and an expected count and divides by the expected count, so large gaps and small expectations both weigh more. This is the goodness-of-fit test (@def:f4-12-goodness-of-fit), and its degrees of freedom are the number of groups minus one.
- A contingency table sorts the same individuals by two groupings, rows against columns, with margin totals and a grand total (@def:f4-12-contingency-table). Under no link, the count expected in a cell is its row total times its column total, divided by the grand total (@def:f4-12-expected-count). These expected counts keep both margins and need not be whole numbers.
- The chi-square test of a table runs the same statistic cell by cell and reads it as a p value (@sec:the-chi-square-test-of-a-table). The degrees of freedom are the rows minus one times the columns minus one (@def:f4-12-table-df), so a two by two table has one. A small p value says the two groupings are linked, not that one caused the other and not how large the effect is; report the shares alongside.
- The chi-square curve is an approximation that holds when the counts are large. When any expected count falls below 5, its p value is not to be trusted (@def:f4-12-small-counts), and the exact test, which counts the chances directly instead of reading a curve, takes its place (@def:f4-12-exact-test).

@fig:f4-12-summary puts the chapter on one picture.

::: figure fig:f4-12-summary {fig=f4-12-summary width=0.9 alt="A single picture of the method for counts. On the left, one count becomes a proportion with a standard error bar. In the middle, two paired bars of observed against expected feed into the chi-square sum, written as the sum of squared gaps over expected. On the right, a two by two table with its margins shaded feeds the same chi-square sum, because the expected counts come from the margins. An arrow from the chi-square sum points to a chi-square curve with its tail shaded, labelled p value. A note at the bottom reads if any expected count is below five, use the exact test. A heading across the top reads compare what you saw against what no effect would give."}
The chapter in one picture. Cover the labels and say how a count becomes a proportion, how observed and expected counts make the chi-square statistic, where the expected counts come from in a table, and when to swap in the exact test.
:::

## New terms

| New term | Section |
| --- | --- |
| proportion | @sec:a-count-is-not-a-measurement |
| chi-square statistic | @sec:against-an-expected-share |
| goodness-of-fit test | @sec:against-an-expected-share |
| degrees of freedom | @sec:against-an-expected-share |
| contingency table | @sec:the-contingency-table |
| chi-square test | @sec:the-chi-square-test-of-a-table |
| exact test | @sec:when-the-counts-are-small |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{p}$ | a sample proportion, a count divided by its total | @sec:a-count-is-not-a-measurement |
| $n$ | the number of units in the sample | @sec:a-count-is-not-a-measurement |
| $\mathrm{SE}$ | the standard error, the likely distance from the truth | @sec:a-count-is-not-a-measurement |
| $O$ | an observed count in a group or a cell | @sec:against-an-expected-share |
| $E$ | the count expected there under the rule being tested | @sec:against-an-expected-share |
| $\chi^2$ | the chi-square statistic, the summed scaled squared gaps | @sec:against-an-expected-share |

## Recall

Close the book and answer on paper. The last question goes forward in this volume.

::: check chk:f4-12-recall
1. Why does a count need a proportion and a standard error rather than a mean and a standard deviation?
2. Write the chi-square statistic in words, and say what each term measures.
3. In a contingency table, how do you work out the count expected in a cell if the two groupings are not linked?
4. How many degrees of freedom does a goodness-of-fit test with four groups have, and how many does a three by two table have?
5. What does a small p value from a chi-square test of a table say, and what does it not say?
6. When should you drop the chi-square test and use the exact test instead? (This chapter, looking ahead to the small samples of later work.)
:::
