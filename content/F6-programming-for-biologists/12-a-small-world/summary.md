---
title: Summary
---

- In a cellular automaton the next state of a place comes from one rule, which looks at the place and at its neighbours (@sec:a-rule-for-one-square).
- A grid is a slice of rows. In each step the program reads the old grid and writes a new one. A glider travels, although no square moves (@sec:gliders-on-the-grid).
- In an agent-based model each agent carries its own state and acts on what is near it. (@sec:agents-that-walk-and-eat).
- When each new copy of a gene comes from an old copy taken by chance, the share of a neutral variant drifts. Its mean over many populations stays at $k/m$, and in the end each population has only one variant (@sec:a-gene-in-a-small-world).
- The order of a loop and the moment of a change are rules too. To find them, turn the world, swap the places, and compare with a case that you know (@sec:the-rule-you-did-not-mean).
- A world that looks like life has passed one test. Write down what you left out, use many seeds, and look for a number that could show that the rules are wrong (@sec:what-a-small-world-can-tell).
- The size of a world must fit the question (@sec:small-world-across-scales).

You can now write a world with places, agents and chance. For the milestone program of this part, take one thing from here: print the seed next to the result. @fig:f6-12-summary puts the chapter on one picture.

::: figure fig:f6-12-summary {fig=f6-12-summary width=1 alt="Six pictures in a ring of arrows: a square with its neighbours, a row that becomes a column, a die with rows of circles, two uneven lines over time, a right and a lopsided shape, and a patch of six-sided scales. The last arrow leads back to the first picture."}
From one rule to a claim about life, and back. Cover the words and say what each step guards against.
:::

## New terms

| New term | Section |
| --- | --- |
| cellular automaton | @sec:a-rule-for-one-square |
| method | @sec:gliders-on-the-grid |
| agent-based model, agent | @sec:agents-that-walk-and-eat |
| neutral variant, genetic drift, fixation (in words) | @sec:a-gene-in-a-small-world |

## Symbols

| Symbol | Meaning |
| --- | --- |
| $m$ | number of copies of a gene in the population |
| $k$ | number of copies that are of the variant |

## Recall

Close the book and answer on paper.

::: check chk:f6-12-recall
1. Say the rule of the Game of Life in two sentences.
2. Why does the program make a new grid in each step?
3. What does the star in `(s *snail)` do?
4. The walking snails left more green than the estimate. Which assumption of the estimate was wrong?
5. A variant has 5 of 20 copies and makes no difference. What is its mean share in the next generation, and what is the chance that it is the only one left in the end?
6. Name two ways to look for a rule that you did not mean.
7. A world looks like the living thing. Name one more test that it should pass.
8. How do you get a random order of 100 things, and how do you get the same order again tomorrow? (Chapter 11, Dice.)
9. A map has names of animals as its keys. In which order does `for name := range counts` go through it? (Chapter 5, Many things.)
10. What is the difference between the share in a sample and the share in the whole population? (Volume F4, Chapter 7.)
:::
