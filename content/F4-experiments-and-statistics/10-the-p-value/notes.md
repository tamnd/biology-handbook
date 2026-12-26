---
title: Notes
---

## Talk about it

1. The chapter says 0.05 is a convention, not a law. If a field agreed tomorrow to move its line to 0.005, what would get better and what would get worse? Think about both kinds of mistake, and about the small, real effects that a tighter line would start to miss.
2. A result that is not significant is often reported as showing no effect. Why is that wrong, and what would a careful writer say instead when a small study comes back above the line? Think about the difference between a true blank and a study too small to tell.
3. The base rate behind a test is a judgement, not a measurement: how likely was the idea to be real before you looked? Is it fair to let that judgement change how much you trust a p value, when two people might judge the base rate differently? What keeps this from becoming a way to dismiss any result you dislike?

One thing to try with a friend: each of you writes down ten yes-or-no questions about the world, some with answers you both know to be true and some you both know to be false, then you test them with a made-up coin-toss rule that calls a question true at p below 0.05. Count how many of the false questions slip through. You will see the false-alarm rate in the flesh, and see why the share of your true calls depends on how many true questions you started with.

## History

The p value and the significance level come from two schools that did not agree. Ronald Fisher set out the p value for working scientists in *Statistical Methods for Research Workers* in 1925, and he offered one in twenty as a handy line while saying plainly that the worker should pick a level to suit the case [@fisher1925]. He widened the account in *The Design of Experiments* in 1935, where the logic of the null hypothesis and the test of significance took their lasting shape [@fisher1935]. For Fisher the p value was a measure of how the data sat with the null, read afresh each time, not a fixed rule.

The language of the two errors, the significance level as a rate you fix in advance, and the power of a test came from Jerzy Neyman and Egon Pearson in the early 1930s, who built testing as a rule for deciding between two hypotheses with known long-run error rates. The type I and type II errors, and the trade between them, belong to their framework. The textbook test taught today is a blend of the two schools, Fisher's p value poured into Neyman and Pearson's fixed line, and the blend hides a real disagreement about what a test is for.

The misreadings are as old as the method, and the warnings against them have grown louder. Jacob Cohen set out the transposed conditional in plain words in 1994, under the title that the earth is round at p below 0.05 [@cohen1994]. John Ioannidis argued in 2005 that most published findings are false, drawing the base rate into the open [@ioannidis2005]. David Colquhoun worked the false-discovery arithmetic for biologists in 2014 and pressed the case for replication [@colquhoun2014]. In 2016 the American Statistical Association took the rare step of a formal statement on the p value, listing what it is not and warning against the 0.05 wall [@wasserstein2016].

## Where the idea is used

The p value sits at the end of almost every test in this volume. The two-group comparison of Chapter 11 reports one, and so do the tests for counts and for more than two groups in the chapters that follow. The significance level and the two errors return in Chapter 15, where the question of how many units to measure is in the end the question of how much power you want against a missed effect. The base rate and the false-discovery problem come back wherever many tests are run at once, as in the study of many genes, where a stricter rule than a single 0.05 line is needed. The habit this chapter teaches, to read the size of the effect and its interval beside the p value, carries into every result you will report.

## Other books

- *The Analysis of Biological Data* builds the p value from randomisation on real biological data and keeps the meaning in plain words throughout [@whitlock2020].
- *The Design of Experiments* is where the test of significance took its lasting form, still worth reading for Fisher's own voice [@fisher1935].

## The main papers

- Fisher gave working scientists the p value and the one-in-twenty line, with the warning to fit the level to the case [@fisher1925].
- Cohen set out the transposed conditional, the swap at the root of the two commonest misreadings [@cohen1994].
- Ioannidis brought the base rate into the open and argued that most published findings are false [@ioannidis2005].
- Colquhoun worked the false-discovery arithmetic for biologists and pressed the case for replication [@colquhoun2014].
- The American Statistical Association set out, in a formal statement, what the p value is and is not [@wasserstein2016].
