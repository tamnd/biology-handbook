---
title: A small world
---

::: figure fig:f6-12-opening-plate {fig=f6-12-opening-plate width=1 alt="A green and black lizard from above. Its skin is a lattice of small scales in a pattern like a maze. Below are two enlarged pieces of skin. In the first a green scale has a frame, and five of its six neighbours are green. In the second the framed scale is black."}
An ocellated lizard, and one of its scales. The chance that a scale changes colour depends on the colours around it. A program with a rule made the pattern of this drawing.
:::

A young ocellated lizard, *Timon lepidus*, is brown with white spots. As it grows up, each scale turns green or black, and then something strange goes on for years: now and again a single scale flips from one colour to the other [@fofonjka2021]. In the end the back looks like a green and black maze.

Researchers scanned the skin of growing lizards again and again, about 2,000 scales on each of two animals [@jahanbakhsh2022]. How many neighbours of a scale have its own colour? The more there were, the higher was the chance that the scale flipped, as in @fig:f6-12-opening-plate.

No scale has a plan of the maze. A rule for one, done by all, step after step, gives a pattern that stands in no line of the rule.

You can build a world like that from boxes in rows, loops, functions and dice. In this chapter squares live and die, snails graze, and the copies of a gene are lost by chance. You will also write a rule that you did not mean, and learn how to find it. At the end stands the hard question: when a small world looks like life, what has it told you about life?

## Goals

After this chapter you can:

- write a rule for one square or one animal, and let a program carry it out for all of them;
- store a grid as a slice of rows, and write a function that belongs to a type;
- compare a world of agents with an estimate by hand;
- explain why the share of a gene that makes no difference drifts, and why its mean stays;
- find a rule that nobody meant to write;
- say what a small world can tell about a living one, and what it cannot.

## Are you ready?

The answers are at the start of the solutions.

::: check chk:f6-12-ready
1. `clean := raw` for two slices: how many rows of boxes are there afterwards? (Chapter 5, Many things.)
2. What do you pass to `rand.New(rand.NewPCG(seed, 1))` a second time to get the same numbers again? (Chapter 11, Dice.)
3. What is a known answer good for, when you test a function? (Chapter 6, Tests.)
4. What does a function such as `func isHeavy(massGrams float64) bool` give back? (Chapter 4, Functions.)
5. You draw a sample of 20 seeds from a drawer in which a quarter of the seeds are red. How many red seeds do you expect, and will you get this number each time? (Volume F4, Chapter 5.)
:::

## The map of the chapter

@fig:f6-12-chapter-map shows the way.

::: figure fig:f6-12-chapter-map {fig=f6-12-chapter-map width=1 alt="A winding path with six stops: a square with its neighbours, a glider, a snail on green squares, rows of letters, a lopsided shape in a grid, and a question mark between a grid and a patch of scales."}
The six stops are the sections from @sec:a-rule-for-one-square to @sec:what-a-small-world-can-tell.
:::

## Predict

Write your answers on paper, and keep it until the end of the chapter.

1. Twenty snails creep over a glass of 400 squares. Each hour a snail moves to a square beside its own and eats it bare if it is green. A bare square has a chance of 5 percent to be green again an hour later. What share of the glass is green after many hours?
2. A population has 12 copies of a gene. In each generation, 12 new copies are made, each from an old copy taken by chance. No copy is better than another. From how many of the first 12 copies do all copies come after 1,000 generations?

The answers are in @sec:agents-that-walk-and-eat and @sec:a-gene-in-a-small-world.
