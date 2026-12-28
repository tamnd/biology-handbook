---
title: Two groups
---

::: figure fig:f4-11-opening-plate {fig=f4-11-opening-plate width=1 alt="Two panels, each with a control group and a treated group drawn as a column of points, with a short line at the mean of each group. The left panel, headed a clear gap, has two tight columns: the treated points sit well above the control points, and the gap between the two means is far wider than the scatter within either group. The right panel, headed a gap buried in spread, has the same two means the same distance apart, but each column is spread so wide that the two clouds of points overlap and the gap is lost in the scatter. The same gap between the means tells a different story depending on how wide the groups spread."}
The same gap between two means, drawn twice. The points are made up for this chapter. On the left the two groups are tight, so the gap between their means stands clear of the scatter and the treatment looks real. On the right the groups are spread so wide that the two clouds overlap, and the same gap could be the luck of which units fell in which group. A gap on its own says nothing. This chapter weighs the gap between two means against the spread within the groups, and turns the two into one number you can test.
:::

You have two groups of measurements and one question: do they differ, or is the gap between them the sort that chance throws up? The treated plants grew a little taller than the controls, the mice on the new feed gained a little more, one field yielded a little above the other. In each case you can see a gap between the two means. The gap on its own cannot answer the question, because two groups drawn from the same source almost never give exactly the same mean. Some gap is there every time, from the luck of which units fell in which group. The question is whether the gap you see is larger than that luck would give.

The answer rests on a comparison you have already met in a plot. A gap between two means means one thing when the groups are tight and another when they are spread. If the points within each group cluster close, a clear gap between the means is hard to explain by luck. If the points within each group spread so wide that the two clouds overlap, the same gap could be nothing. So the gap has to be read against the spread. The t test is the tool that does this reading. It takes the gap between the two means as the signal, takes the spread within the groups as the noise, and divides the one by the other to get a single number, the t statistic, that says how many noise-widths of gap you have.

A large t means the gap stands well clear of the noise, so chance is a poor explanation. A small t means the gap is lost in the noise, so chance explains it with ease. To turn t into the plain statement of how often chance would reach so large a value, you compare it against the t distribution, a curve that is wider than the normal bell when the sample is small, because a small sample leaves the spread itself uncertain. From there the work joins the two ideas of the chapters before. The t test answers the same question as the permutation test of Chapter 9, by a short formula rather than by shuffling, and the gap it measures can be given with a confidence interval, as in Chapter 8, rather than as a single verdict.

This chapter builds the t statistic one piece at a time, draws the curve you read it against, works a two-group comparison by hand, and ends with the paired test, the version you use when the two groups are matched unit for unit and the matching lets you cancel a nuisance that would otherwise drown the effect.

## Goals

After this chapter you can:

- say why a gap between two means cannot be read on its own, and name the two parts, the signal and the noise, that the t statistic sets against each other;
- build the t statistic for two groups: the difference of the means over the standard error of that difference, and say what each piece measures;
- explain why the t distribution is wider than the normal curve for a small sample, and what the degrees of freedom count;
- work a two-group comparison by hand from the group means, the spreads and the sizes, and read the result as the permutation test and the confidence interval would give it;
- use the paired t test when the units are matched, and say why pairing removes a nuisance that the two-group test leaves in the noise.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-11-ready
1. What is the mean of a set of numbers, and how do you work it out? (School mathematics.)
2. What does the standard deviation of a group measure, in words? (Volume F4, Chapter 7.)
3. The standard error of a mean falls as the sample grows, while the standard deviation does not. What is the difference between the two? (Volume F4, Chapter 8.)
4. The permutation test shuffles the group labels many times to see how large a gap chance would give. What does one shuffle stand for? (Volume F4, Chapter 9.)
5. A p value of 0.02 comes out of a test. What does that number say, in plain words? (Volume F4, Chapter 10.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-11-chapter-map. The first two stops build the t statistic, the middle stop draws the curve you read it against, the fourth works a comparison by hand, and the last matches the units in pairs.

::: figure fig:f4-11-chapter-map {fig=f4-11-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, signal over noise, two short columns of points with a gap between their means. Two, build the t, a fraction bar with a gap on top and a spread below. Three, the t curve, a bell with a dashed taller bell behind it to show the t curve sits lower in the middle and fatter in the tails. Four, a worked comparison, a small grid of numbers. Five, pairing, two points joined by a short line. The first stops build the statistic, the middle draws its curve, and the last two use it."}
Five stops, in the order you meet them. You weigh signal against noise in @sec:signal-over-noise, build the t statistic in @sec:building-the-t, read it against the t curve in @sec:the-t-distribution, work a comparison by hand in @sec:a-worked-comparison, and match the units in pairs in @sec:pairing.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. Two groups of plants have means that differ by 2 centimetres. In the first study each group is tight, with a spread of about 1 centimetre; in the second study each group is spread by about 5 centimetres. In which study is the 2-centimetre gap the stronger evidence of a real difference, and why?
2. You compare a treatment against a control in two ways. In the first you take ten plants at random for each group. In the second you take ten pairs of plants, each pair grown side by side, one treated and one not. Which way do you expect to catch a small effect more surely, and why?

@sec:signal-over-noise answers the first question, and @sec:pairing answers the second.
