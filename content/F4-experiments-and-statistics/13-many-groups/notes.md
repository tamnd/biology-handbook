---
title: Notes
---

## Talk about it

1. The chapter says to run one overall test before any pairwise comparison. Yet the question a biologist most wants answered is often which group beat which, not whether the groups differ at all. Why is it still worth asking the broad question first? What would go wrong if you skipped it and went straight to the pairs?
2. A planned comparison is one you named before seeing the data. Why should it matter, for the strength of a result, whether you decided on a comparison before or after you looked? The numbers are the same either way.
3. The Bonferroni correction guards against a false alarm by making every test stricter, at the cost of missing real effects. When would you rather risk a false alarm than miss a true difference, and when the other way round? Think of a screen for a harmful side effect against a search for a new drug.

One thing to try with a friend: each of you invents four groups of five numbers, in secret, some with the groups truly apart and some with the groups alike, then you swap only the four group means and the within-group spread and try to guess each other's F before working it out. You will feel how the ratio depends on both spreads at once.

## History

Analysis of variance comes from Ronald Fisher and the farm trials at Rothamsted in the 1920s, where a single field carried many plots under many treatments and the old habit of comparing them two at a time broke down. Fisher set out the method in *Statistical Methods for Research Workers* in 1925, and placed it inside the wider design of experiments in his 1935 book [@fisher1925; @fisher1935]. His idea was to account for the whole spread of a set of data at once, splitting it into the part due to the treatments and the part left over, and to judge the first against the second.

The ratio itself was named later. George Snedecor, who did much to spread Fisher's methods among biologists, tabulated the distribution of the ratio of two variances and wrote it with the letter F in Fisher's honour, and the name stuck [@snedecor1934]. The problem of the pile of comparisons is older than any one fix, but the plain correction most often taught carries the name of Carlo Bonferroni through a 1961 paper by Olive Jean Dunn, who set out how to split a significance level across many comparisons [@dunn1961].

## Where the idea is used

Analysis of variance is the workhorse of the experimental sciences. Any time a biologist compares growth, yield, expression or survival across three or more treatments, strains or doses, the first test is almost always an analysis of variance. It extends far past the one-way case of this chapter: a two-way analysis separates the effects of two treatments applied together, such as a feed and a light level, and asks whether they add up or interact. The same split of spread into named parts sits under the fitting of lines in Chapter 14 and under the larger models of later statistics. The guard against many comparisons returns wherever a study tests many things at once, from a screen of thousands of genes to a trial with many outcomes.

## Other books

- *Statistical Methods for Research Workers* is where Fisher set out analysis of variance for the working scientist; it shaped how biology has analysed experiments ever since [@fisher1925].
- *The Design of Experiments* places the method inside the plan of an experiment, where the treatments and the randomisation are chosen so the analysis can speak [@fisher1935].
- *The Analysis of Biological Data* works through one-way and two-way analysis of variance on real biological data, with the plots kept ahead of the formulas [@whitlock2020].

## The main papers

- Fisher built analysis of variance and taught it to a generation of scientists [@fisher1925].
- Snedecor tabulated the distribution of the variance ratio and named it F for Fisher [@snedecor1934].
- Dunn set out the Bonferroni correction for splitting a significance level across many comparisons [@dunn1961].
