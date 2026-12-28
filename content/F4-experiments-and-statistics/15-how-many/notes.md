---
title: Notes
---

## Talk about it

1. This chapter asks you to fix the sample size before the study, from a guess at the effect size and a target power. Yet the effect size is the one thing you do not yet know, since that is why you are running the study. Is it honest to plan around a number you have made up? What does the guess stand for, and what goes wrong if you skip it and gather whatever units come to hand?
2. A power of 0.80 has become the usual target, the way five in a hundred became the usual significance level. Both are conventions, not laws. When would you want a power well above 0.80, and when would a lower one be fair? Think of a trial for a dangerous disease against a first look at a new idea.
3. An underpowered study that finds nothing is weak evidence, as the chapter says. But an underpowered study that does find something can mislead even more, because the effects it catches are the ones that chance has pushed up. Why does a small, barely significant study tend to overstate the effect it reports? What would you want to see before you trusted such a result?

One thing to try with a friend: each of you picks a true effect size in secret, from 0.2 to 1.0, then draws samples of a chosen size and runs the two-group test. Count how often each of you catches the effect. You will feel the power curve from the inside, and see how a small effect hides from a small sample.

## History

The idea that a study can be too small to find what it looks for is old, but the tools to measure it came with the work of Jerzy Neyman and Egon Pearson around 1930, who set the two kinds of mistake side by side and named the power of a test as the chance of avoiding the second. For a generation that framework stayed in the hands of theorists. Jacob Cohen, a psychologist, found that it was being ignored in practice: in a 1962 survey he worked out the power of the studies in a year of a leading journal and found that, on average, they had less than an even chance of detecting an effect of medium size [@cohen1962]. He gathered the methods and tables for doing better into *Statistical Power Analysis for the Behavioral Sciences*, first published in 1969 and best known in its second edition of 1988, which made effect size and power part of how a study is planned [@cohen1988].

The simple rule of this chapter, that a two-group study needs about sixteen over the squared effect size in each group, was put in that neat form by Robert Lehr in 1992, though the same calculation fills Cohen's tables [@lehr1992]. The 16 is a rounding up of 15.7. The warning has not aged. A 2013 review found that across much of neuroscience the typical study still had low power, with all the waste and false confidence that brings [@button2013].

## Where the idea is used

A power calculation is now a required part of the plan for most funded trials and for any study that uses animals, where an underpowered study wastes lives as well as effort and an overpowered one wastes them too. Ethics committees and grant panels ask to see the calculation before the work begins. The same thinking guides a field survey, where the number of sites or samples sets the smallest difference the survey could detect, and a laboratory assay, where the number of replicates sets the smallest change in signal worth trusting. Beyond planning a single study, the idea of power explains why a body of small studies on the same question can disagree, and why the pooling of many studies in a review can see what each one by itself could not.

## Other books

- *Statistical Power Analysis for the Behavioral Sciences* is the source book for effect size and power, with tables for every common test and a careful account of how to choose an effect size to plan around [@cohen1988].
- *The Analysis of Biological Data* introduces power and sample size for the biologist, tied to the same tests it teaches elsewhere, with worked examples on real data [@whitlock2020].

## The main papers

- Cohen surveyed the power of published studies and found that they had on average less than an even chance of detecting a medium effect, which began the modern concern with power [@cohen1962].
- Lehr gave the rule of sixteen, a one-line sample-size guide for the common two-group comparison [@lehr1992].
- Button and colleagues showed that low power was still widespread decades later, and traced its cost in wasted effort and unreliable findings [@button2013].
