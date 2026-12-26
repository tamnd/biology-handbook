---
title: Notes
---

## Talk about it

1. The chapter weighs a gap between what you counted and what a rule predicts. When a cross misses a three to one ratio by a little, you forgive it as chance; when it misses by a lot, you doubt the rule. Where would you draw the line, and does putting a number on the gap make the line fairer, or only move the argument to the choice of threshold?
2. A chi-square test of a table can say that a treatment and survival are linked without saying the treatment caused the survival. Think of a case where two counts are linked through a hidden third factor, so the link is real but the cause is not what it seems. How would you tell a true cause from a shared factor?
3. The rule that no expected count should fall below 5 is a working limit, not a law. Why do you think a soft rule of thumb like this survives, when the exact test is now a click away? When is it worth reaching for the exact test even with larger counts?

One thing to try with a friend: each of you tosses a coin 40 times and records the heads and tails, then you work out the chi-square statistic against the even split you both expected. Compare how far each run sat from 20 and 20, and whether either run would have made you doubt a fair coin. You will see how often chance by itself makes a gap that looks suspicious.

## History

The question of this chapter is as old as genetics. Gregor Mendel, counting the offspring of pea crosses in the 1860s, read his ratios straight from the tallies: three round seeds to one wrinkled, three tall plants to one short [@mendel1866]. He had no formal test, so he judged the fit by eye and by the weight of large counts, and his numbers sat so close to the ratios that later readers wondered whether the fit was too good. What his work lacked was a way to say how close is close enough, and how far a cross may drift before the ratio is in doubt.

That way arrived in 1900, when Karl Pearson set out the chi-square statistic and the goodness-of-fit test [@pearson1900]. Pearson gave the sum of squared gaps over expected counts, worked out the curve its value should follow when the expectation holds, and so turned a vague sense of misfit into a p value. His test let a biologist weigh a set of counts against a predicted share, a genetic ratio among them, and decide whether the gap was the kind chance makes. It is one of the oldest tests still in daily use.

The small-count limit came from Ronald Fisher a generation later. Fisher saw that Pearson's curve was an approximation that failed when a cell expected only a handful, and in *The Design of Experiments* of 1935 he set out the exact test, which counts the chances of every table with the same margins and needs no curve [@fisher1935]. His worked case, a colleague who claimed she could taste whether the milk or the tea went into the cup first, is the best known example of a two by two table tested by direct count. The exact test and the chi-square test have sat side by side ever since, the first for thin tables and the second for full ones.

## Where the idea is used

The chi-square test is one of the most used tests in biology, because so much data is counts. Genetics leans on the goodness-of-fit test to check an observed ratio of phenotypes against the ratio a cross predicts. Ecology uses the contingency table to ask whether a species and a habitat go together, or whether two traits are linked across a sample. Epidemiology lays exposure against disease in a two by two table and reads the link. The proportion and its standard error, the first idea of the chapter, run under every survey and every survival study that reports a rate. The caution about cause against link returns in the two-group comparison of Chapter 11 and wherever an observed tie might hide a third factor.

## Other books

- *The Analysis of Biological Data* works the chi-square test and the contingency table on real biological counts, and is close to the approach of this chapter [@whitlock2020].
- *The Design of Experiments* is the book that set out the exact test and much of the logic of weighing a result against chance [@fisher1935].

## The main papers

- Mendel read genetic ratios from counts of pea offspring, the first use of counts to uncover a biological rule [@mendel1866].
- Pearson set out the chi-square statistic and the goodness-of-fit test, turning a gap between observed and expected counts into a p value [@pearson1900].
- Fisher set out the exact test for small tables, which counts the chances directly rather than reading a curve [@fisher1935].
