---
title: The shuffle
---

::: figure fig:f4-09-opening-plate {fig=f4-09-opening-plate width=1 alt="Two panels of the same six root lengths. The left panel, headed what we saw, shows the three control roots as open circles low on the scale, from eleven to seventeen, and the three treated roots as filled circles high on the scale, from twenty to twenty-six. A dotted level marks each group mean, fourteen for the control and twenty-three for the treated, and a bracket between the two means is labelled nine millimetres. The right panel, headed one shuffle, shows the same six points at the same heights, but the open and filled tags have been dealt out again at random, so two high points are now open and two low points are now filled. The two group means have moved close together and the bracket between them is short, one millimetre. If the fertiliser did nothing, the tags are ours to swap, and most swaps give a small gap."}
The same six root lengths, twice. The lengths are made up for this chapter, and the scale starts at ten millimetres. On the left are the roots as the experiment labelled them: three control roots low, three treated roots high, and a gap of nine millimetres between the two group means. On the right the same six numbers keep their heights, but the control and treated tags have been dealt out again at random. The gap between the means has shrunk. This chapter asks how often a chance deal of the tags gives a gap as wide as the one you saw, and makes that count the test.
:::

You have run a fair experiment. Three seedlings were fed a fertiliser and three were given plain water, the roots were measured after a week, and the treated roots came out longer: a mean of twenty-three millimetres against fourteen for the control, a gap of nine millimetres. The design was sound and the measurements were careful. One question still stands between you and the claim that the fertiliser works. Could the luck of the draw have handed you a gap this wide even if the fertiliser did nothing at all?

The question is fair because the six seedlings differed before you touched them. Some would have grown longer roots than others whatever you fed them. When you split six unlike seedlings into two groups of three, the two group means will differ a little by the split on its own, and now and then the split will put the three longest-rooted seedlings in one group by chance. You need to know whether a gap of nine millimetres is the kind of gap the split throws up on its own, or whether it is too wide for that.

This chapter answers the question with a count you can do by hand. Here is the idea in one sentence. If the fertiliser did nothing, then the label on each seedling, treated or control, is a tag that could have gone either way, so you take the six root lengths you measured, deal the two tags out again at random, and work out the gap between the group means that this new deal gives. Do that for every way the tags could fall, and you have a list of the gaps that chance produces on its own. The share of that list as wide as the nine millimetres you saw is your answer. That share is the test. It is called the permutation test, because each deal is one way of permuting the labels across the data.

The method rests on one plain thought: under the claim that the treatment did nothing, the group labels carry no information, so the data would have looked the same under any shuffle of them. Everything else follows by counting. You choose a number to measure the gap, you list what that number comes to under every shuffle, and you read off how extreme the real gap is against that list. No table of a named curve, no formula you take on trust. You build the yardstick yourself from the data in front of you, and the logic is in plain sight the whole way.

## Goals

After this chapter you can:

- say why, if the treatment did nothing, the group labels are arbitrary and the data are the same under any shuffle of them;
- choose a test statistic for a two-group comparison, and work out the difference of the group means for the data you measured;
- build the null distribution of that statistic by shuffling the labels, by hand for a small sample where every shuffle can be listed;
- read a p value off the null distribution as the share of shuffles at least as extreme as the real result, and tell a one-sided from a two-sided count;
- say how the number of shuffles sets how sharp the p value is when the sample is too large to list every shuffle.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-09-ready
1. Work out the mean of the three numbers 20, 23 and 26. (School mathematics.)
2. A bag holds twenty tickets and one of them is red. You draw one ticket without looking. Write, as a fraction, the chance that it is the red one. (School mathematics.)
3. In how many ways can you choose three seedlings out of six to form a group? You may list them if you cannot recall the count. (School mathematics.)
4. In Chapter 3 you met random assignment. Why do you hand the split of units into treated and control to a chance device rather than choose it yourself? (Volume F4, Chapter 3.)
5. In Chapter 2 you met the control group. What does the control group show you that the treated group on its own cannot? (Volume F4, Chapter 2.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-09-chapter-map. The first stop sets the thought that the test rests on, the next two build the yardstick and read it, and the last says what to do when the sample is too large to list every shuffle.

::: figure fig:f4-09-chapter-map {fig=f4-09-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, the labels are arbitrary, an open circle and a filled circle with arrows swapping them. Two, choose a statistic, two level lines with a two-headed arrow for the gap between them. Three, build the null by shuffling, a small deck of cards. Four, read the p value, a small mound of bars with the low bar at the far right shaded. Five, how many shuffles, scattered dots about a dotted level. The first stop is the idea, the middle stops build and read the test, and the last handles a sample too large to list."}
Five stops, in the order you meet them. You see why the labels are arbitrary in @sec:the-labels-are-arbitrary, choose the difference of means as the statistic in @sec:choose-a-statistic, build the null distribution by shuffling in @sec:build-the-null-by-shuffling, read the p value off it in @sec:read-the-p-value, and learn how the shuffle count sets the sharpness in @sec:how-many-shuffles.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. There are twenty ways to split the six seedlings into a group of three and a group of three. Of those twenty splits, how many do you think give a gap between the group means as wide as the nine millimetres you saw, or wider? Write a number from one to twenty.
2. Suppose the fertiliser truly does nothing, and you still run this test. Out of a hundred such experiments, in roughly how many would the test hand you a gap of nine millimetres or more by the luck of the split? Write a rough number.

@sec:read-the-p-value answers the first question, and @sec:how-many-shuffles bears on the second.
