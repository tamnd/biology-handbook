---
title: Dice
---

::: figure fig:f6-11-opening-plate {fig=f6-11-opening-plate width=1 alt="On the left a tilted cup lets twelve dice fall on a table, and a shore crab sits beside them. On the right a screen shows two rows of numbers from 1 to 6, with the words no hand, one rule. A question mark stands between the two."}
Two ways to throw dice. On the left, twelve dice of 1894 and one of the crabs that their owner measured. A machine has only a rule.
:::

Raphael Weldon was a professor of zoology in London, and he measured shore crabs, crab after crab [@weldon1893crab]. In 1894 he wrote to his colleague Francis Galton about another piece of work. He had thrown twelve dice 26,306 times and had noted how many of them showed a five or a six [@dimitriadis2016dice]. If one throw and one note take ten seconds, that is 73 hours at the table.

A fair die shows a five or a six in one throw of three. That is a share of 0.3333. Weldon found 0.3377. Is this small difference the play of chance, or were his dice not fair?

Why should a person who measures animals care about dice? Because chance is at work in each table of measurements. You weigh ten penguins, and another ten would give another mean. To judge what a number is worth, you must have seen what chance can do.

A computer could throw all these dice in the time of a breath. But a computer has no hand, as @fig:f6-11-opening-plate shows. It carries out the lines that you wrote, and the same lines give the same result each time. How can a machine that cannot throw make dice? And what can you learn from its dice about ten real penguins?

## Goals

After this chapter you can:

- show with pencil and paper how a rule makes numbers that look like chance;
- let a Go program throw dice and draw samples, with a seed that you print beside the result;
- write a test for a program whose result is known only on average;
- choose between drawing with and without putting back;
- find out by the bootstrap how sure a mean is, and say when its answer is wrong.

## Are you ready?

The answers are at the start of the solutions.

::: check chk:f6-11-ready
1. What is `38 % 16` in Go? (Chapter 2, Names and numbers.)
2. The slice `masses` has ten values. Which index has the last one, and what does `masses[:4]` hold? (Chapter 5, Many things.)
3. A test function calls `t.Errorf`. What happens? (Chapter 6, Tests.)
4. A paper gives a mean with a 95 percent confidence interval. What does the 95 promise? (Volume F4.)
:::

## The map of the chapter

@fig:f6-11-chapter-map shows the way, from a rule on a sheet of paper to a colony of penguins that nobody has weighed.

::: figure fig:f6-11-chapter-map {fig=f6-11-chapter-map width=1 alt="A path with six stops: a rule, a ring of dots; a seed over a pea pod; a test, a hill between two limits; samples, a group of penguins and an arrow to one of them; the bootstrap, a hill with a bracket; and where it fails, a large penguin outside a fence."}
Six stops. You make a rule in @sec:a-machine-that-cannot-throw, plant a seed in @sec:the-seed-of-the-dice, and test the program in @sec:does-the-dice-program-work. You draw samples in @sec:samples-from-a-list, ask how sure a mean is in @sec:the-bootstrap-interval, and look at the limits in @sec:when-the-bootstrap-fails.
:::

## Predict

Write your answers on paper and keep the paper.

1. A program throws a die ten times with the seed 11. Tomorrow you run it again on another computer. How many of the ten throws will be the same?
2. You have the body masses of ten penguins and nothing else. Can a program find out from these ten numbers how far their mean may lie from the mean of the whole colony? And can it find out how heavy the heaviest bird of the colony is?

