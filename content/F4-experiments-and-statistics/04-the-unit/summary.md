---
title: Summary
---

- The experimental unit is the smallest thing you assign a treatment to on its own, the thing free to vary from one to the next once the treatment is set (@sec:what-gets-the-treatment). Keep it apart from the thing you measure: in the mouse study the unit is the mouse and the measured thing is the cell. The unit depends on how you give the treatment, not on what the treatment is.
- A repeat comes in two kinds (@sec:biological-and-technical). A biological replicate is a fresh independent unit, a new draw from the variation you care about. A technical replicate is a repeat look at one unit, a new look at an old draw. Only biological replicates add to the n your confidence rests on; technical replicates steady each unit's value and no more.
- Pseudoreplication is counting repeat looks at one unit as if they were independent units (@sec:the-common-fault). It wears a nested coat, a repeated coat and a shared coat, and one survey found it in nearly half of a sample of studies [@lazic2018]. It makes the n bigger, the error bars shorter and the p value smaller, while the biology stays the same.
- Counting the looks fools you because the looks at one unit are alike (@sec:why-it-fools-you). With correlation r inside a unit, the spread of a mean of m looks carries the factor $1 + (m-1)r$, so once r is above 0 the extra looks help less and less. The number of fresh draws your data is worth, the effective sample size, is the number of units, not the number of looks.
- The cure is two steps: make one number for each unit first, then compare the units (@sec:doing-it-right). The count is the number of units, the error bar is built from them, and it is honestly wide for a small study. To buy more confidence, add units, not looks.

@fig:f4-04-summary puts the chapter on one picture.

::: figure fig:f4-04-summary {fig=f4-04-summary width=1 alt="A single picture of the unit. Across the top a line reads count the units, not the looks. On the left, three mice, each with a cloud of cell dots beside it, are bracketed as three units, many looks each. An arrow to the right, labelled step one, one number per unit, turns each mouse into a single dot. In the middle the three dots of the treated mice stand in one column and three dots of dummy mice in a second column, each column with its mean and a wide error bar beside it. A bracket under them reads step two, compare the units, n equals three per side, the bar is honestly wide. To the right, behind a dashed line, a warning triangle marks the wrong path, where the cell dots are poured into one heap and pooled as three hundred, drawn with a falsely narrow error bar and the note the bar lies. A line at the foot reads the spread is the spread of units."}
The chapter in one picture. Cover the labels and say, for the left, what the unit is and what a look is; for the middle, the two steps of the cure and why n is three; and for the warning, what the pooled count does to the error bar and why the bar lies.
:::

## New terms

| New term | Section |
| --- | --- |
| experimental unit | @sec:what-gets-the-treatment |
| replication | @sec:biological-and-technical |
| pseudoreplication | @sec:the-common-fault |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $m$ | the number of looks taken at one unit | @sec:why-it-fools-you |
| $r$ | the correlation inside a unit, how alike two looks at it are | @sec:why-it-fools-you |
| $\sigma^2$ | the variance of a single measurement | @sec:why-it-fools-you |

## Recall

Close the book and answer on paper. The last two questions go back to earlier chapters and forward in this volume.

::: check chk:f4-04-recall
1. What is the experimental unit, and how does it differ from the thing you measure?
2. Give the difference between a biological replicate and a technical replicate in one sentence each.
3. What is pseudoreplication, and name its three common coats.
4. Why does pooling the looks shrink the error bar when the biology has not changed?
5. Write the two steps that analyse a nested study the right way.
6. A study measures 100 cells from each of 3 mice. What is the honest n, and what does the 300 count? (This chapter.)
7. In the factor $1 + (m-1)r$, what happens to the gain from extra looks as r rises towards 1? (This chapter.)
8. You want more confidence from a small study. Should you take more looks per unit or run more units, and why? (This chapter, and Chapter 15.)
:::
