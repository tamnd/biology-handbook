---
title: Notes
---

## Talk about it

1. The permutation test makes its own yardstick by shuffling the data, and it leans on no named curve. Why do you think the named curves, such as the one behind the t test of Chapter 11, were taught first for most of the last century, when the shuffle is plainer to follow? Think about what each one costs to work out by hand.
2. The chapter counts a result as evidence by how rare it is under the claim that the treatment did nothing. Is rareness the same as importance? A gap can be rare under the dull claim and still be too small to matter in the field. Say how you would keep the two apart.
3. The smallest p value three against three can give is one in twenty. Some fields fix a line at 0.05 and call a result below it worth reporting. What goes wrong if you treat that line as a wall, with 0.049 on one side and 0.051 on the other? How does the permutation test, where the p value is a count of deals, help you see the line for what it is?

One thing to try with a pack of cards: deal six cards, call three of them treated and three control by their suit, and read off a difference of the face values. Reshuffle and deal again, twenty times, and tally the differences. You will build a null distribution by hand and feel how most deals land near the middle.

## History

The idea belongs to Ronald Fisher, who set it out in *The Design of Experiments* in 1935 [@fisher1935]. In the book's first chapter a lady claims she can taste whether the milk or the tea went into the cup first, and Fisher works out how many ways eight cups could be split into four poured each way, then asks how often the lady's score would come up by chance. That count over the arrangements of the labels is a permutation test, and Fisher used it to argue that the logic of a test lives in the randomisation of the experiment itself, not in any assumed curve. Edwin Pitman set the method on a firmer footing in the late 1930s, showing how it gives an exact test for a difference between groups.

For most of the century the test was admired and little used, because the counting was beyond hand or desk calculator for any real sample. Fisher himself leaned on the named curves as a workable stand-in for the shuffle. Cheap computing turned the test from a thought into a tool: once a machine could draw a hundred thousand shuffles in a moment, the permutation test became a plain and general way to get a p value with few assumptions, and it is now a first choice when the shape of a statistic is unknown or the sample is odd. Michael Ernst's review of 2004 lays out the modern form and its reach [@ernst2004].

## Where the idea is used

The shuffle is the gentlest door into the p value, which Chapter 10 names and weighs. The two-group comparison of Chapter 11 can be run as a permutation test or as the t test, and the two agree closely when the groups are even humps; seeing the shuffle first makes the t test's p value less of a mystery. The same shuffling logic reaches counts in Chapter 12, where Fisher's exact test counts the tables a two-by-two split could give, and many groups in Chapter 13. Across biology the permutation test is the tool of choice when the data will not sit inside a named curve, from gene expression screens to ecology, because it asks so little and shows its working.

## Other books

- *The Design of Experiments* is where the randomisation test begins; its first chapter builds the idea from the tea tasting [@fisher1935].
- *The Analysis of Biological Data* teaches the permutation test on real data beside the named-curve tests, at the level of this volume [@whitlock2020].

## The main papers

- Fisher set out the test as a count over the arrangements the randomisation allows [@fisher1935].
- Ernst reviews the modern permutation test, its exactness and its reach, and the computing that made it practical [@ernst2004].
