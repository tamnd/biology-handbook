---
title: Summary
---

- If the treatment did nothing, the group labels are arbitrary: they changed no measurement, so the data would have looked the same under any shuffle of them (@sec:the-labels-are-arbitrary). Labels that can be dealt out in any order without changing the data are exchangeable, and exchangeable labels are what the claim that the treatment did nothing means in plain terms.
- To compare the two groups you boil each one down to a single test statistic (@def:f4-09-test-statistic). For a two-group comparison the difference of the group means is the natural choice, and for the measured roots it comes to a gap of 9 millimetres, treated ahead (@sec:choose-a-statistic).
- Build the null distribution by shuffling the labels across the fixed measurements and working out the statistic for each shuffle (@def:f4-09-null-distribution). For six roots split three against three there are twenty deals, few enough to list, and the difference of means runs from minus nine to plus nine with a mound on zero (@def:f4-09-permutation-test).
- Read the p value as the share of the shuffles at least as extreme as the real result (@sec:read-the-p-value). One deal in twenty reaches plus 9 millimetres, so the one-sided p value is 0.05; two deals in twenty reach 9 millimetres in either direction, so the two-sided p value is 0.10. Fix the side from the question before you look.
- For a sample too large to list every deal, draw a large random sample of shuffles instead (@sec:how-many-shuffles). The share of those shuffles as extreme as the result estimates the p value, and the wobble of the estimate shrinks as the square root of the shuffle count, so more shuffles sharpen the picture at a known rate.

@fig:f4-09-summary puts the chapter on one picture.

::: figure fig:f4-09-summary {fig=f4-09-summary width=0.9 alt="A single picture of the permutation test in four steps, left to right, joined by arrows. First, the six root lengths as one column of points, marked pool the six. Second, the same points, now three open and three filled in a mixed order, marked deal the labels. Third, the open and the filled points in two columns with a line at each mean and an arrow between the lines, marked score the gap. Fourth, a histogram of the scores with its low far right bar shaded, marked count the tail. A banner across the top reads if the treatment did nothing, the labels are ours to deal. A note at the bottom reads the one-sided p value is the share of deals that reach the real gap."}
The chapter in one picture. Pool the measurements, shuffle the two labels across them, score the gap of each deal, and the scores build a histogram whose shaded tail is the one-sided p value. Cover the labels and say what each step does and why the shaded share is the answer.
:::

## New terms

| New term | Section |
| --- | --- |
| test statistic | @sec:choose-a-statistic |
| null distribution | @sec:build-the-null-by-shuffling |
| permutation test | @sec:build-the-null-by-shuffling |
| one-sided and two-sided | @sec:read-the-p-value |

## Symbols

This chapter uses no symbols. The method is a way of counting over shuffles of the data, and the symbols for the p value and the test statistics it feeds begin in Chapter 10.

## Recall

Close the book and answer on paper. The last question goes forward in this volume.

::: check chk:f4-09-recall
1. Why, if the treatment did nothing, are the group labels arbitrary, and what does that let you do to the data?
2. What is a test statistic, and why is the difference of the group means a fair choice for a two-group comparison?
3. How do you build the null distribution of the statistic, and what does it stand for?
4. How do you read a p value off the null distribution, and what is the difference between a one-sided and a two-sided count?
5. When the sample is too large to list every deal, how do you run the test, and what sets how sharp the p value is?
6. The permutation test here gives a p value by counting. The next chapter names that number and asks what counts as small. What is the smallest p value three roots against three roots can give, and why? (This chapter, looking ahead to Chapter 10.)
:::
