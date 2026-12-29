---
title: Summary
---

- A right program can be too slow. The walk of 1,000 words along the genome of lambda takes 72 million comparisons and half a second, and the same work for a million reads and *E. coli* takes a night (@sec:a-program-that-runs-all-night).
- An algorithm is a method in exact steps. Its order of growth says how the steps grow with the data: a walk grows as $n$, and all pairs grow as $n^2$ (@sec:count-the-steps-of-a-program).
- A map goes to the right drawer at once. A binary search halves a sorted list and needs 16 looks for 48,478 words. The price is memory, and the time to make the table (@sec:a-better-place-to-look).
- Measure each part with a clock before you change it, and small pieces with a benchmark. The gain of the whole program is limited by the part that you repair (@sec:measure-before-you-change).
- Goroutines share work between cores. When two of them write in one box, counts get lost without a message. Give each its own box, and send the totals through a channel (@sec:many-hands-at-once).
- First right, then measured, then faster if it matters. Keep the slow program as the test of the fast one (@sec:fast-enough-to-stop).
- From a phage to the largest genome, the walk grows more than three million times, and the binary search grows from 16 looks to 38 (@sec:program-speed-across-scales).

@fig:f6-13-summary puts the ways to more speed side by side.

::: figure fig:f6-13-summary {fig=f6-13-summary width=1 alt="Four panels. (a) A long row of boxes with an arrow that visits each: a walk, n steps. (b) A row of cards cut in half again and again: a sorted list, at most 16 looks for 48,478 words. (c) A cabinet with one open drawer: a map, 1 question. (d) Four workers with a box each, and arrows to one sum: many hands, at best times the number of cores."}
The chapter in one picture. For each panel, say what you pay for it.
:::

You can now say before the start how long a program will run, find the part that takes the time, and choose between a better place to look, more hands, and a good night's sleep.

## New terms

| New term | Section |
| --- | --- |
| algorithm | @sec:count-the-steps-of-a-program |
| order of growth | @sec:count-the-steps-of-a-program |
| binary search | @sec:a-better-place-to-look |
| parallel program | @sec:many-hands-at-once |
| data race | @sec:many-hands-at-once |

## Symbols

| Symbol | Meaning | Where |
| --- | --- | --- |
| $n$ | the number of data values, here of reads or of letters | @sec:count-the-steps-of-a-program |

## Recall

Close the book and answer on paper. The questions go back to earlier chapters, and the last two to Volume F4.

::: check chk:f6-13-recall
1. Why must a program not depend on the order in which `range` walks along a map? (Chapter 5.)
2. What makes a good known answer for a test? (Chapter 6.)
3. What does the Phred score 20 say about a letter? (Chapter 9.)
4. Why does the raw file stay as it is, while the program writes a new one? (Chapter 7.)
5. What does the seed of a random program do for a reader who runs it again? (Chapter 11.)
6. You want half the standard error of a mean. How many times more values do you need? (Volume F4.)
7. Why is a random sample better than the first hundred things on the pile? (Volume F4.)
:::
