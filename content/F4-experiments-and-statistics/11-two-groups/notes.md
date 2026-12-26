---
title: Notes
---

## Talk about it

1. The t test gives a single number and a p value, and it is easy to report that number and stop. Yet the chapter asks you to draw the two groups first. What can the plot show you that the t and its p value cannot? Think of a case where the t looks fine but the plot would stop you.
2. Welch's form, which keeps the two spreads apart, works whether the spreads match or not, and costs little when they do. Given that, is there any good reason left to teach the pooled form at all? Argue both ways.
3. Pairing can turn an empty result into a clear one, as the littermate mice showed, but only when the pairing is set before the data are seen. Why is it a cheat to pair units after the fact by sorting them to look alike? What would go wrong?

One thing to try with a friend: each of you invents two small groups of six numbers with the same gap between their means but a different spread, swaps only the two means and the two spreads, and guesses the other's t before working it out. You will feel how the spread, not the gap, drives the answer.

## History

The t test comes from a brewery. William Sealy Gosset worked at Guinness in Dublin, where he had to judge barley and yeast from samples of only a few, far too few for the methods of the day, which assumed the spread was known. In 1908 he worked out the curve that the mean of a small sample follows when its spread is estimated from the same sample, the curve this chapter calls the t distribution, and published it under the pen name "Student", because Guinness did not let its staff publish [@student1908]. For years the result was known only as Student's distribution, and the letter t came later. Ronald Fisher saw its importance, gave it a firmer footing and spread its use through his work on the design of experiments, and the two-sample form, for comparing two groups, grew from there.

The form that keeps the two spreads apart came later still. Bernard Welch, in 1947, worked out how to compare two means when the two groups do not share a spread, and how many degrees of freedom the resulting t should be read against [@welch1947]. For a long time the pooled form was taught first, because its degrees of freedom were a whole number easy to look up in a printed table; Welch's adjusted degrees of freedom are awkward to compute by hand. With a computer the awkwardness is gone, and Welch's form is now the sound default, which is why this chapter builds it first.

## Where the idea is used

The two-group comparison is the most common test in all of biology. A drug trial sets a treated arm against a placebo arm and asks whether the gap in outcome is more than chance. A field study sets a sprayed plot against an unsprayed one. A lab sets cells with a gene switched off against cells with it left on. In each the shape is the one this chapter built: a gap between two means, weighed against the spread within the groups, read against the t curve. The paired form runs wherever the units come matched: before and after on the same patient, left and right on the same body, two leaves on the same plant, littermates split between treatment and control. When more than two groups are compared at once, the same signal-over-noise idea grows into the analysis of variance, which the later chapters of this volume reach.

## Other books

- *The Analysis of Biological Data* works the two-sample and paired t tests on real biological data, and keeps the plot of the groups ahead of the formula throughout [@whitlock2020].

## The main papers

- Gosset, writing as "Student", gave the distribution of the mean of a small sample whose spread is estimated from the sample itself [@student1908].
- Welch gave the way to compare two means when the two groups do not share a spread, with the degrees of freedom to read the result against [@welch1947].
