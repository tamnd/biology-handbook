---
title: Reading Python
---

::: figure fig:f6-14-opening-plate {fig=f6-14-opening-plate width=1 alt="A penguin sits in a cloth bag that hangs from a spring scale under three poles. Beside it is a page with three boxes of program text, marked 1, 3 and 4. They hold three readings, take off 150, and print the mean, 3450.0 g."}
A penguin on the scale, and the page of a stranger. The page takes the mass of the bag off three readings and prints a mean. The readings and the bag are an example with made-up numbers, built on the first three masses of the penguin table [@horst2020].
:::

You find a file on the web page of a study. It is one page long. Somebody weighed three Adélie penguins (*Pygoscelis adeliae*) in a bag that hung from a spring scale, as people do on the penguin islands [@gorman2014]. Then they took the mass of the bag off each reading and printed the mean, 3450.0 g.

The page looks tidy. There are three short pieces of program, and under the last one stands the answer. Each line is right. No line is missing. And yet the number is wrong. If you type the same lines into a computer and run them from top to bottom, you get another mean.

The only trace of the fault is in the margin. The three pieces carry the numbers 1, 3 and 4. Where is 2?

The page is written in Python, a language that you have not learned. You do not need to write it to find the fault. You know loops, functions, lists and tables from Go, and a good part of Python is these same things in other clothes. This chapter teaches you to read it, to run what others wrote, and to change one line of it without fear.

## Goals

After this chapter you can:

- say what stands on the page of a notebook, and what the running Python holds in its memory;
- read a Python function with a loop, and find the line that a Python error message points to;
- follow a calculation that takes a whole column at once;
- read the penguin analysis in Python and find each step of your Go program in it;
- see from the numbers in the margin that cells ran out of order, and say what these numbers cannot show;
- run a notebook again from a new start, and make a small change with a test.

## Are you ready?

These four questions look back at earlier chapters. The answers are at the start of the solutions.

::: check chk:f6-14-ready
1. What does `gcFraction("ATGCGC")` give, and what does the function do with an empty text? (Chapter 4, Functions.)
2. `masses` is a slice with three values. Which number does its last place have? (Chapter 5, Many things.)
3. What does the loop `for _, mass := range masses` do? (Chapter 5, Many things.)
4. Four penguins have the masses 3,750 g, 3,800 g, 3,250 g and NA. What is the mean, and by which number do you divide? (Chapter 7, Files and tables.)
:::

## The map of the chapter

@fig:f6-14-chapter-map shows the way, from a page that you cannot trust yet to a number that you can use.

::: figure fig:f6-14-chapter-map {fig=f6-14-chapter-map width=1 alt="A path with six numbered stops: a page with boxes, the signs of Go and Python side by side, a column with an arrow to a second column, a penguin beside a table, three boxes numbered 1, 3 and 2, and a sheet with a tick."}
Six stops, one for each section from @sec:a-notebook-from-a-stranger to @sec:trust-a-notebook-after-a-test.
:::

## Predict

Write your answers on paper before you read on.

1. Look at the opening picture again. The pieces have the numbers 1, 3 and 4, and the mean is 3450.0 g. What did the writer do between 1 and 3? What should the mean be?
2. A study took hundreds of thousands of such pages from the web and let a machine run each one again, from top to bottom. Out of 100 pages, how many gave the results that stood on the page?

@sec:cells-run-out-of-order answers both questions.
