---
title: Names and numbers
---

::: figure fig:f6-02-opening-plate {fig=f6-02-opening-plate width=1 alt="An Adélie penguin hangs in a bag under a spring scale, beside a notebook with 3800. An arrow leads to four named boxes with N1A2, 3800, 186 and 39.5."}
A bird on the ice and the same bird in the memory of a machine. In the notebook stands a bare number. In the memory each value lies in a box with a name on it. The four values belong to one female Adélie penguin.
:::

It is November 2007, on Torgersen Island near the coast of Antarctica. Two people have lifted an Adélie penguin (*Pygoscelis adeliae*) from her nest. One of them slips her into a bag and hangs the bag on a scale. The other holds a pencil in a cold glove and writes. A flipper is measured, then the beak, and she goes back to her nest. In the table of the study she is the bird N1A2, the second adult at nest 1 [@gorman2014]. One of her numbers is 3800.

Now cover the table and look at the number 3800 with nothing around it. Is it the mass of the bird or the depth of a dive? Is it in grams or in ounces? Did the person take off the bag? The two people on the ice knew. A machine has no penguin in mind. It adds 3800 to the length of a flipper without a sound, and it prints the sum.

A biologist lives with numbers that mean something. A machine keeps numbers that mean nothing, unless you say what they are. So how do you give a number to a machine and still know, a year later, what it was?

## Goals

After this chapter you can:

- keep a value under a name in a program, change it, and say what each box of the memory holds after each line;
- choose a type for a count, a measured number, a text, and an answer of yes or no, and foresee what a division does with each;
- put the unit into the name of each quantity, and use the units to find a wrong formula;
- say why `0.1 + 0.2` is a little more than `0.3` in a machine, and compare two measured numbers with a tolerance;
- recognise a number that has outgrown its box, and choose a box that is large enough.

## Are you ready?

These questions come from Chapter 1 and from Volume F4. The answers are at the start of the solutions.

::: check chk:f6-02-ready
1. In what order does a machine carry out the lines between the braces of `func main() {` and `}`? (Chapter 1.)
2. What do the numbers in `./main.go:7:2:` at the start of an error message tell you? (Chapter 1.)
3. A program runs with no error message. Does this show that its answer is right? (Chapter 1.)
4. A scale shows steps of \qty{50}{g}. Can it tell a bird of \qty{3800}{g} from one of \qty{3810}{g}? (Volume F4.)
5. How do you work out the mean of three numbers? (Volume F4.)
:::

## The map of the chapter

@fig:f6-02-chapter-map shows six stops. At the last two, a machine and arithmetic on paper part ways.

::: figure fig:f6-02-chapter-map {fig=f6-02-chapter-map width=1 alt="A path with six stops: a named box, eggs and a ruler, a tag, a flask and a spoon, an arrow between two marks, a box that spills over."}
Six stops, one for each of the first six sections of the chapter.
:::

## Predict

Write your answers on paper before you read on, and keep the paper.

1. You sow 20 seeds and 17 of them sprout. A program divides 17 by 20 and prints the answer. What does it print?
2. One bacterium becomes two, two become four, and a program doubles its count again and again. What will the program print when the count is too large for its place in the memory: an error message, the largest number that fits, or something else?

The answers come in the second and the sixth section.
