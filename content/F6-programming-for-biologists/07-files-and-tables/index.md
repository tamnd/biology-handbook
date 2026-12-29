---
title: Files and tables
---

::: figure fig:f6-07-opening-plate {fig=f6-07-opening-plate width=1 alt="Two Adélie penguins with the labels N2A1 and N2A2 stand at a nest of pebbles with one egg. A small table under them gives flipper 195 mm and mass 3,250 g for N2A1, and NA in both cells for N2A2."}
One nest, two birds, two rows of a table. The first bird was measured and the second was not. NA is short for "not available". Drawing made for this chapter, with the values of the data [@horst2020].
:::

In November 2007 two Adélie penguins (*Pygoscelis adeliae*) kept a nest of pebbles on Torgersen, a small island beside the Antarctic Peninsula. People who studied the birds waited until the first egg lay in a nest, and then caught both adults for a few minutes. They measured the beak with calipers and the flipper with a ruler, weighed the bird in a bag on a spring scale, took a little blood, and let it go [@gorman2014].

At nest number 2 one bird has its numbers: a flipper of \qty{195}{mm} and a mass of \qty{3250}{g}. Its partner has none. The table says "Adult not sampled." and does not say why.

All the birds of three summers went into one table with 344 rows and 17 columns, and the authors gave it to everyone [@horst2020]. You can open it, and you will. It is more like a drawer of real specimens than like the neat lists of a textbook. There are commas in odd places, notes in the margin, and holes such as the one of nest number 2.

How does a program read such a table, and what should it do with a bird that nobody measured? Fill the hole with a zero, and a penguin without weight walks into your mean. Throw the row away without a word, and nobody will ever know that it was there. This chapter looks for a third way.

## Goals

After this chapter you can:

- open a text file in a program, read it line by line, and stop with a clear message when the file is not there;
- say why cutting a line at each comma gives a wrong column, and read a table with a reader that respects quotes;
- turn a table with one column for each day into a tidy table with one row for each observation;
- tell a missing value from a zero, and show what each does to a mean;
- write a program that cleans a table and leaves one line of text for each decision that it made.

## Are you ready?

These four questions look back at the last chapters and at Volume F4. The answers are at the start of the solutions.

::: check chk:f6-07-ready
1. A function gives back a value and an error. What do you look at first, and why? (Chapter 4, Functions.)
2. You ask a map for a name that is not in it. What do you get? (Chapter 5, Lists, maps and records.)
3. Three birds weigh 3,000 g, 3,500 g and 4,000 g. What is their mean, and what happens to it when you add a fourth value of 0?
4. A sample has a [[sampling-bias|sampling bias]]. What does this mean? (Volume F4, Chapter 5.)
:::

## The map of the chapter

@fig:f6-07-chapter-map shows the way, from a row of letters on a disk to a sentence about penguins.

::: figure fig:f6-07-chapter-map {fig=f6-07-chapter-map width=1 alt="A path with six numbered stops: a sheet of text, a line of text with scissors, a seedling beside a table, a table with one tinted cell, a list with a pencil, and three penguins of three sizes."}
Six stops, one for each section from @sec:what-is-inside-a-data-file to @sec:penguins-in-three-groups.
:::

## Predict

Write your answers on paper before you read on.

1. A program cuts each line of the penguin table at every comma and takes the column of the body mass. Will it stop with an error, give the right mean, or give a wrong mean?
2. One of 344 cells holds the letters NA in place of a mass. A program turns NA into 0 and goes on. Will the mean body mass become too large, become too small, or stay the same?

@sec:commas-quotes-and-columns answers the first question, and @sec:the-empty-cell-of-a-table answers the second.
