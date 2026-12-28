---
title: When chance rules
---

A measured concentration is an honest number, but it is an average. It is an average over many cells, because the measurement takes a population at once, and an average over many moments, because a molecule is made and broken all the time. When the count per cell is large, the average describes every cell well. When the count is small, it does not. A cell with an average of one copy does not hold one copy at every moment. It holds zero copies at some moments, one at others, and two now and then, and the average over them is one.

This is the honesty behind the nanomolar rule. The rule says one nanomolar is about one molecule in a bacterium, and that is true on average. But a single cell at a single moment may hold none of the molecule, or two, and chance decides which. At nanomolar, whether a reaction can happen at all is a matter of chance, because the one molecule that drives it may or may not be present. The smooth concentration is a convenient fiction that holds only when the count is large.

Chance shares the molecules out in a known pattern. When molecules are made and broken at random and do not stick together, the count in a cell follows the pattern that the physicist Siméon Poisson described, and two simple facts of that pattern are all you need. First, the typical scatter in the count from cell to cell is about the square root of the average count. Second, the fraction of cells that hold none is about $e$ raised to minus the average count.

::: remark rem:f1-05-poisson (Two facts about a small count)
When a molecule is made and broken at random, with an average count $\bar{N}$ per cell, the spread in the count from cell to cell is about $\sqrt{\bar{N}}$, and the fraction of cells with no copy at all is about $e^{-\bar{N}}$. So the relative spread, the scatter divided by the average, is about $1/\sqrt{\bar{N}}$. A large count is steady: at $\bar{N} = \qty{1e8}{}$ the relative spread is about one part in ten thousand. A small count is ragged: at $\bar{N} = \qty{1}{}$ the spread is as large as the average itself.
:::

Put the average at one copy, the nanomolar case, and the scatter is loud.

::: estimate est:f1-05-empty-cells (How many cells hold none?)
Take an average count of $\bar{N} = \qty{1}{}$ copy, the nanomolar case in an *E. coli*. The fraction of cells holding no copy at all is about
$$ f = e^{-\bar{N}} = e^{-1} \approx \qty{0.37}{}. $$
So when the average is one copy, about a third of the cells hold none at that moment, about a third hold one, and the rest hold two or more. No cell holds "one point zero" copies. The average of one is spread across whole numbers, and a large share of cells are empty.
:::

This is not a fault in the measurement. It is what a small count means. @fig:f1-05-chance draws it: a field of cells with an average of one copy each, some empty and some with two or three, beside a field with a large average, where every cell looks the same. The large count hides its grain; the small count shows it.

::: figure fig:f1-05-chance {fig=f1-05-chance width=0.85 alt="Two fields of cells side by side, each a grid of sixteen small rounded boxes standing for cells, with dots inside for molecules. On the left, an average of one copy each: the boxes differ, some empty, some with one dot, a few with two or three, so the field looks ragged. A label reads average one copy, about a third empty. On the right, a large average: every box holds a dense, near-equal spray of dots, so the field looks uniform. A label reads large average, every cell alike. The picture shows that a small count scatters from cell to cell while a large count looks the same everywhere."}
Chance rules when the count is small. On the left, cells with an average of one copy each: about a third hold none, a third hold one, and the rest hold two or more, so the field is ragged. On the right, cells with a large average: every cell looks the same, because the relative spread shrinks as the count grows.
:::

The single-molecule microscope of the opening made this visible in a living bacterium.

::: evidence ev:f1-05-single-molecule (Does every cell hold the same number of copies?)
*Question.* When a protein sits at a low average concentration, does every cell hold the same count, or does the count scatter from cell to cell?

*Method.* Taniguchi and co-workers tagged each of more than a thousand *E. coli* proteins with a fluorescent marker and counted the molecules in each of many single cells, one molecule at a time [@taniguchi2010].

*Control.* Averaging the single-cell counts reproduced the concentration measured in bulk over the whole population, so the single-cell counts were reading the same quantity as the usual measurement.

*Result.* The count scattered from cell to cell. Proteins present at a low average copy number showed the largest relative scatter, with a spread close to the square root of the mean, as a random sharing predicts.

*Rules out.* The scatter rules out the cell as a smooth solution in which every copy number equals the average. At a low count the average is a centre, not a description of each cell.

*Open.* The measurement does not by itself say how much of the scatter the cell holds in check, and how much it uses as a signal. That is the study of noise in gene expression, taken up in later volumes.
:::

So read a measured concentration with its grain in mind. At millimolar, the count is a crowd and the average is the cell. At nanomolar, the count is a handful and the average is a centre that no single cell need sit on. This answers the second Predict question: two good papers can agree that a transcription factor averages one nanomolar, and the cells still need not hold the same number, because at about one copy the count is ruled by chance. The honest statement is not "each cell holds one copy" but "the cells hold about one copy on average, and the spread is as large as the average."

::: check chk:f1-05-average
A protein averages one copy per cell across a population. A classmate writes "so every cell has one copy." Why is this wrong, and what is the honest statement?
:::

::: check chk:f1-05-spread
The relative spread in a count is about $1/\sqrt{\bar{N}}$. Work it out for an average of \qty{100}{} copies and for an average of \qty{1e6}{} copies. Why does a large count look steady?
:::

::: check chk:f1-05-why-chance
Why does whether a reaction happens "become a matter of chance" at nanomolar, when it does not at millimolar? Use the counts you found in @sec:from-molar-to-copies.
:::
