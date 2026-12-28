---
title: Counting molecules
---

::: figure fig:f1-05-opening-plate {fig=f1-05-opening-plate width=1 alt="A single Escherichia coli cell drawn large as a rounded rod, labelled with its volume, one femtolitre, which is the same as one cubic micrometre. Inside the cell sits one small filled dot, labelled one molecule. Below the cell a short line of arithmetic reads: one nanomolar times one femtolitre times Avogadro's number is about one. The plate says that a molecule held at one nanomolar is present at about one copy in a bacterium, so a concentration turns into a count of molecules through the volume of the cell and Avogadro's number."}
One nanomolar is about one molecule in a bacterium. A concentration becomes a count when you multiply it by the volume of the cell and by Avogadro's number. At one nanomolar an *E. coli* holds about one copy, so whether a reaction happens at all is then a matter of chance. The volume and the counting bridge come from [@milo2015] and [@phillips2012].
:::

In 2010 Yuichi Taniguchi and co-workers in the laboratory of Sunney Xie built a microscope sensitive enough to count single protein molecules inside single living *Escherichia coli* cells, one molecule at a time [@taniguchi2010]. They looked at more than a thousand different proteins. Many sat at only a few copies in a cell. Two sister cells, grown side by side from one parent, often held different numbers of the same protein. A measured concentration had always been read as a smooth quantity, the same in every cell. Under this microscope it broke into separate molecules that you could count on your fingers, and that chance shared out unevenly between cells.

This chapter teaches the skill behind that picture: how to turn a concentration into a count of molecules, and a count back into a concentration. The bridge is short. A concentration is a count divided by a volume, so a count is a concentration multiplied by a volume, once you carry both through Avogadro's number. With the volume of a cell in hand, any concentration becomes a count of copies per cell, and any count of copies becomes a concentration.

The anchor of the chapter is one question: how many molecules is one nanomolar inside one cell? An *E. coli* has a volume near one cubic micrometre, about one femtolitre. Work the sum, and one nanomolar comes out at about one molecule in that cell. So at nanomolar a bacterium holds roughly one copy, and whether a reaction happens is then a matter of chance, not of a smooth concentration. Hold that result, and you can read the inside of a cell as a set of countable things, some present in their millions and some present as a lone molecule.

## Goals

After this chapter you can:

- turn a concentration into a count of molecules per cell, using the volume of the cell and Avogadro's number;
- turn a count of molecules per cell back into a concentration;
- recall the volumes of a bacterium, a yeast cell and a human cell, each to about a factor of two;
- state the nanomolar rule, that one nanomolar is about one molecule in the volume of a bacterium, and use it to judge a count;
- say why a small count means chance rules, so a single cell may hold zero or two copies when the average is one;
- read a measured concentration as an average over many cells and many moments, not as the exact count in one cell.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f1-05-ready
1. What is an [[order-of-magnitude|order of magnitude]], and how many orders of magnitude lie between \qty{1}{nM} and \qty{1}{mM}? (@sec:powers-of-ten.)
2. Why is the volume of a cell quoted as a range with a condition, not as a single exact number? (@sec:how-big-is-a-cell and Chapter 2.)
3. What is a mole, and about how many things are in one mole? (School chemistry, and @sec:honest-digits-across-scales.)
4. About how long and how wide is one *E. coli* cell, and so about what is its volume? (Volume C1, and @sec:the-tour-of-sizes.)
5. What does a concentration of "one molar" mean, in moles for each litre? (School chemistry.)
:::

## The map of the chapter

The way through the chapter is in @fig:f1-05-chapter-map. The first three stops build the tools: the counting bridge, concentration as a count over a volume, and the cell volumes to know by heart. The fourth stop joins them to turn a concentration into a count, and back. The fifth meets the honesty of the number. The last two place the idea across the scales of life and clear up the common mistakes.

::: figure fig:f1-05-chapter-map {fig=f1-05-chapter-map width=0.9 alt="A path with seven stops, in two rows, each read from left to right, each with a number and a small icon. One, the counting bridge, three rungs joining grams, moles and molecules. Two, concentration is a count over a volume, a box with dots divided by its size. Three, the volumes to know, three cells of growing size. Four, from molar to copies, a concentration axis mapped to a count. Five, when chance rules, scattered dots with some boxes empty. Six, across scales, a ladder. Seven, wrong ideas to watch for, a warning triangle. The first three build the tools, the fourth joins them, the fifth meets the honesty of the number, and the last two place it and clear up mistakes."}
Seven stops, in the order you meet them. You build the counting bridge in @sec:the-counting-bridge, read concentration as a count over a volume in @sec:concentration-is-count-over-volume, and learn the cell volumes in @sec:the-volumes-to-know. You join them in @sec:from-molar-to-copies, meet the honesty of a count in @sec:when-chance-rules, and gather it all in @sec:counting-molecules-across-scales and @sec:counting-molecules-wrong-ideas.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. A protein is held at \qty{1}{nM} inside one *E. coli* cell. Is that about one copy, about a thousand copies, or about a million copies? Write your guess and your reason.
2. Two careful papers both measure a transcription factor at an average of \qty{1}{nM} in a growing *E. coli*. Must every cell then hold the same number of copies? Write your guess.

@sec:from-molar-to-copies answers the first question, and @sec:when-chance-rules the second.
