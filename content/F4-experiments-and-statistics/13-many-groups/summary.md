---
title: Summary
---

- Do not run a t test on every pair of groups. Each test has its own chance of a false alarm, and across many tests the chance that at least one cries difference grows fast: six tests on four alike groups carry about a one in four risk, not one in twenty (@sec:why-not-many-t-tests). This is the problem of multiple comparisons.
- Ask one question of all the groups at once: do they differ at all? Analysis of variance answers it by splitting the total spread of the pooled data into a between-group part, the scatter of the group means around the grand mean, and a within-group part, the scatter of the measurements around their own group means (@def:f4-13-anova).
- The F statistic is the ratio of the between-group mean square to the within-group mean square (@def:f4-13-f-statistic). A value near one says the groups look no more spread than within-group variation would make them; a large value says the groups are further apart than within-group variation can explain. The running example gave an F of 23.
- Two degrees of freedom turn F into a p value: $k - 1$ for the between-group part and $n - k$ for the within-group part, where $k$ is the number of groups and $n$ the total number of measurements (@sec:degrees-of-freedom). The p value is the area of the right tail of the F distribution beyond your F.
- A significant F says the groups are not all alike, not which differ from which (@sec:after-a-significant-result). Follow it with the comparisons you planned before the data, and when you make several, make each stricter with a correction such as dividing the level by the number of comparisons.

@fig:f4-13-summary puts the chapter on one picture.

::: figure fig:f4-13-summary {fig=f4-13-summary width=0.9 alt="A single picture of the method. On the left a web of six lines joining four points, marked many t tests, is crossed out, with a note that the false-alarm chance climbs. An arrow points right to one box marked analysis of variance. In the box stand two tight groups of points, each with a line at its mean. A bracket marks the wide gap between the two means as between, a smaller bracket marks the spread of one group as within, and beside them stands the fraction F equals between over within. Below the box a short path reads F, then degrees of freedom, then a p value. A heading across the top reads one test for the one question."}
The chapter in one picture. Cover the labels and say why the web of many t tests is crossed out, what the one box measures against what, and what the F statistic becomes once you add the degrees of freedom.
:::

## New terms

| New term | Section |
| --- | --- |
| multiple comparisons | @sec:why-not-many-t-tests |
| between-group variation | @sec:between-and-within |
| within-group variation | @sec:between-and-within |
| grand mean | @sec:between-and-within |
| mean square | @sec:between-and-within |
| analysis of variance | @sec:between-and-within |
| F statistic | @sec:the-f-statistic |
| degrees of freedom | @sec:degrees-of-freedom |
| F distribution | @sec:degrees-of-freedom |
| planned comparison | @sec:after-a-significant-result |
| Bonferroni correction | @sec:after-a-significant-result |

## Symbols

| Symbol | Meaning | Where |
| --- | --- | --- |
| $F$ | the F statistic, the ratio of the between-group to the within-group mean square | @def:f4-13-f-statistic |
| $k$ | the number of groups in a comparison | @sec:degrees-of-freedom |
| $n$ | the total number of measurements across all the groups | @sec:degrees-of-freedom |
| $\bar{x}$ | the mean of a group | @sec:between-and-within |
| $s^2$ | the variance, used for the between-group and the within-group mean square | @def:f4-13-f-statistic |

## Recall

Close the book and answer on paper. The last question goes forward in this volume.

::: check chk:f4-13-recall
1. Why does testing every pair of several groups raise the chance of a false alarm?
2. What two kinds of spread does analysis of variance split the data into, and what does each measure?
3. What is the F statistic, and what does a value near one mean next to a value well above one?
4. How do you count the two degrees of freedom of an F statistic from the number of groups and the number of measurements?
5. What does a significant F tell you, and what does it not tell you?
6. After a significant F, what is a planned comparison, and why test a few planned comparisons rather than every pair? (This chapter, looking ahead to the study plans of Chapter 15.)
:::
