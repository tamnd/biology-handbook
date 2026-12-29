---
title: Summary
---

- A function is a part of a program with a name. You write a rule once and call it with each cell. A repair in one place reaches every call (@sec:say-it-once-in-a-function).
- At a call the machine makes new boxes and copies the inputs into them. `return` sends copies of the results back. The compiler checks how many inputs there are and their types, but not their meaning or their order (@sec:what-goes-in-and-what-comes-out).
- Give a function one job. What it prints is for your eyes, and what it returns is for the program. The comment above it says what comes back, in which unit, and when there is no answer (@sec:one-job-for-each-function).
- When there is no answer, return an error value with the reason, and not a 0. The caller asks `if err != nil` before it uses the result (@sec:when-a-function-cannot-answer).
- A function cannot change the number that you gave it. Catch the result: `cells = divide(cells)` (@sec:what-a-function-may-change).
- Large tasks are made of small functions. Numbers come up from the inner functions, and errors come up too, with a few words more at each step (@sec:functions-made-of-functions).
- For a ball, the surface for each piece of volume is $6/d$. You decide whether the question makes sense (@sec:functions-across-scales).

@fig:f6-04-summary puts the chapter on one picture.

::: figure fig:f6-04-summary {fig=f6-04-summary width=1 alt="In the middle a box, gcFraction, with a comment line above it. A copy of the letters GGGCGGCGACCT goes in, and the original stays in main. Two ways lead out: one carries 0.83 and nil, the other the words letter N at place 7. Both lead to the question err != nil, and from there to a check mark, use the number, or to an open envelope, read the reason."}
The chapter in one picture. Cover the words and tell the story: what goes in, what stays behind, and the two ways out.
:::

You can now add to the program of this volume a function that takes a sequence and gives its share of G and C, or a reason why there is none. Chapter 6 tests it, and Chapter 8 lets it loose on a whole virus.

## New terms

| New term | Section |
| --- | --- |
| function of a program | @sec:say-it-once-in-a-function |
| error value | @sec:when-a-function-cannot-answer |

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $d$ | width of a ball | $\unit{\micro m}$ |
| $V$ | volume of a ball | $\unit{\micro m^3}$ |

## Recall

Close the book and answer on paper.

::: check chk:f6-04-recall
1. What are the three pieces of the first line of a function, after the word `func`?
2. What happens to the boxes of a function when it returns?
3. Which mistakes in a call does the compiler find, and which not?
4. What is the difference between a function that prints a density and one that returns it?
5. What belongs into a doc comment?
6. What does `nil` say when it stands in the place of an error?
7. Why is NaN better than 0 for an empty sequence, and why is an error better than NaN?
8. Chapter 1, Hello, cell: what does the compiler do with a program that has one mistake against the rules of the language?
9. Chapter 3, Choices and loops: how often do the lines in `for i := range 12` run, and which values does `i` take?
10. Volume F4: why does a count of 21 cells say less about the flask than a count of 210?
:::
