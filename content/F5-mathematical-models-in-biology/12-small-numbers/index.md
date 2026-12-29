---
title: Small numbers
---

::: figure fig:f5-12-opening-plate {fig=f5-12-opening-plate width=1 alt="A drawing of rod-shaped bacteria on a dark ground. Some cells show two colours in equal parts, some mostly the first and some mostly the second. One larger cell holds four wavy threads of the first colour, one of the second, and a circle of DNA with both genes."}
A field of *Escherichia coli* as in the experiment of Elowitz and co-workers [@elowitz2002]. Each cell has two genes for light of two colours, with the same switch. The colours come out unequal all the same. This is a drawing.
:::

Take one bacterium and let it grow into a small crowd on a warm glass slide. All cells have the same DNA, the same food and the same temperature. Give each cell two genes for light, one blue-green and one yellow, with the same switch. One cell glows more in the first colour and its neighbour more in the second. Two genes with one switch, in one drop of the same cell sap, do not do the same thing.

The equations of the earlier chapters describe a number that moves smoothly, as the water does in a bath. But a cell may hold four messages of a gene, and never four and a half. A robin on an island has a daughter this year or she has none. Among millions these small accidents nearly cancel. Among a few they do not.

So this chapter keeps the arrows of Chapter 3, Rates of change, and reads them in a new way. An arrow says how likely the next step is. **What changes when there are only ten molecules, or ten animals, and each birth and death is a matter of luck?**

## Goals

After this chapter you can:

- turn a box with two arrows into chances for one step up and one step down;
- explain why such a count at rest has a variance equal to its mean, and test it with counts from single cells;
- carry out the method of Gillespie with a pocket calculator and random numbers;
- find the chance that a small population dies out by luck, and say what the answer leaves out;
- tell from a set of counts whether the events came one at a time or in bunches;
- decide when an equation without chance is good enough.

## Are you ready?

Answer these five questions first. If an answer does not come, read the named place again. The answers are at the start of the solutions.

::: check chk:f5-12-ready
1. Things are made at a steady rate and each is lost with the same rate for each one. At which level does the number come to rest? (Chapter 3, Rates of change.)
2. What do the mean and the standard deviation tell you about a set of counts? (Volume F4, Chapter 7.)
3. An average cell holds one copy of a molecule. Which share of the cells holds none at this moment? (Volume F1, Chapter 5.)
4. Two events do not influence each other, and each has a chance of 1/2. What is the chance that both happen? (Volume G1, Chapter 3.)
5. What does a model leave out, and why is that no fault? (Chapter 1, What a model is for.)
:::

## The map of the chapter

@fig:f5-12-chapter-map shows the way. The first stop is a measurement, and the next three build the model. Then come two places where luck decides much, and between them you make your own colonies with beans and coins.

::: figure fig:f5-12-chapter-map {fig=f5-12-chapter-map width=0.95 alt="A path with seven stops. Top row: two colours, a cell with two halves; steps by chance, a box with two arrows; the spread at rest, a hill of bars; Gillespie, a stepped line. Bottom row: dying out, a small bird; beans and coins; early luck, a tree of cells with one early branch filled."}
Seven stops. The top row builds the model. The bottom row takes it to birds, to beans on your table and to bacteria.
:::

## Predict

Write your answers on paper before you read on, and keep the paper.

1. The cells of a yeast culture hold four messages of a gene on average. Of 100 cells, how many hold no message at all: none, about 2, or about 20?
2. On an island live three female birds of a rare species. Each year a female has a daughter a little more often than a female dies. What is the chance that the line of these three dies out one day: almost none, about one in ten, or more than a half?
3. Twenty cultures of bacteria grow side by side, each from a few cells. In the end 11 of them hold no mutant. Do the other nine hold about the same number each, or do a few hold nearly all?

@sec:the-spread-of-a-count-at-rest answers the first question, @sec:dying-out-by-bad-luck the second, and @sec:early-luck-makes-jackpots the third.
