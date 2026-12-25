---
title: Notes
---

## Talk about it

1. The chapter argues that the spread of a group is often the news, not a nuisance. Think of a case from biology where how varied a group is matters more than its average, for example the range of beak sizes in a population facing a drought, or the spread of blood pressure in a clinic. What does the mean miss in each case?
2. The standard deviation does not shrink as you measure more, but the uncertainty in the mean does. Many people, including some who should know better, treat a small error bar as proof that a group is uniform. Why is that wrong, and how would you explain the difference to a friend in one sentence?
3. The coefficient of variation lets you compare spreads across scales, and that power can mislead. If a gene in a tumour varies by 30 per cent and a gene in healthy tissue by 10 per cent, is the tumour gene less steady, or could the difference come from how the two were measured? What would you want to know before you trusted the comparison?

One thing to try with a friend: each of you measures the same fifteen things, say leaves from one tree, on your own. Compare your two means and your two standard deviations. The means should be close; seeing how close, and how close the two standard deviations come, is a first taste of how a sample estimate wobbles, which is the subject of the next chapter.

## History

The idea of summing squared distances from a centre is old, and it grew up in astronomy before it reached biology. Astronomers in the early nineteenth century, faced with many slightly different readings of the position of a star, needed a way to combine them and to say how much they scattered, and the method of least squares, which rests on squared deviations, came from that work. The word standard deviation itself was coined late, by Karl Pearson in 1894, as biometry took shape in London and set out to measure the variation of living things with numbers. The word variance, for the square of the standard deviation, came from Ronald Fisher a little later, as he built the methods that this volume teaches.

Why the square, and not the plain distance ignoring its sign, which would also stop the cancelling? The square has properties that make the later theory work: the variance of a sum of independent things is the sum of their variances, a rule with no neat equal for the plain distance, and it is this rule that makes the standard error of the next chapter come out so cleanly. The squared measure won out because it fits together with everything built on top of it, and a biologist inherits that choice rather than making it afresh.

## Where the idea is used

The standard deviation is the ruler against which every later chapter measures an effect. Chapter 8 divides it by the root of the sample size to get the standard error, the spread of the sample mean. Chapter 11 divides a difference between two groups by a spread to get an effect size, a difference read in units of the scatter. The whole machinery of tests, from the permutation test to the t test, compares a real difference with the spread that chance on its own would produce. A reader who holds firmly to the difference between the spread of the individuals and the uncertainty of a summary will not be fooled by the error bars in the rest of the book, nor by those in the papers they read after it.

## Other books

- *The Analysis of Biological Data* introduces variation, the variance and the standard deviation with biological data throughout, and is careful to keep the standard deviation and the standard error apart [@whitlock2020].
- *Experimental Design for the Life Sciences* sets the spread of living things at the centre of why experiments are hard, and why a measure of spread is needed before any test [@ruxton2016].

## The main papers

- Fisher set out the analysis of variation and gave the subject much of its shape, including the word variance for the squared measure of spread [@fisher1935].
