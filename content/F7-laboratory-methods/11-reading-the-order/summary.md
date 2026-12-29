---
title: Summary
---

Three ways turn the order of letters into something that can be seen, and each has its own blind spot: @fig:f7-11-summary shows them side by side.

::: figure fig:f7-11-summary {fig=f7-11-summary width=1 alt="A table with a picture for each of three ways of reading. Chains that stop: seen are the lengths of chains, late bands run together, and the other strand helps. Clusters: seen is the colour in each round, copies fall out of step, and more depth helps. One thread: seen is the current in a hole, a long run of one letter fails, and a second method helps."}
:::

A stop letter ends a growing chain at a known letter, and the lengths of the chains give the order. This is [Sanger sequencing]{.idx} (@def:f7-11-sanger; @sec:chains-that-stop-early).

A colour in place of a lane puts all chains into one lane and the reading into a computer. Late hills run together, first in rows of one letter (@sec:four-colours-in-a-row).

[Short-read sequencing]{.idx} reads millions of clusters at once, one letter and one picture in each round (@def:f7-11-short-read; @mech:f7-11-rounds). The strands of a cluster get out of step, so the last letters are worse. One spoiled picture made ten times more errors in one round (@sec:a-million-short-reads).

[Long-read sequencing]{.idx} follows one molecule (@def:f7-11-long-read). A thread in a pore gives steps of current, and a run longer than the narrow place gives none. A circle is read many times, and the vote removes faults by chance (@sec:one-long-thread-through-a-hole).

Short reads change letters, circle reads miss letters in runs, pore reads do both. Each number has a year (@sec:how-each-machine-goes-wrong).

[Read depth]{.idx} is letters read by letters there are (@def:f7-11-depth). With one error in 100, three reads fail in 3 places of 10,000, and thirty reads practically never, if errors fall by chance (@ex:f7-11-majority). At depth $c$ the part $e^{-c}$ has no read, at best. Depth does not repair an error that all reads share, nor a place where reads do not fit (@sec:thirty-reads-over-one-letter).

The camera sees a crowd and not a letter (@sec:reading-dna-across-scales). A difference from the known genome is not yet a mutation (@sec:reading-dna-wrong-ideas).

## New terms

| Term | Section |
| --- | --- |
| Sanger sequencing | @sec:chains-that-stop-early |
| short-read sequencing | @sec:a-million-short-reads |
| long-read sequencing | @sec:one-long-thread-through-a-hole |
| read depth | @sec:thirty-reads-over-one-letter |

## Recall

::: check chk:f7-11-recall
1. Why can no letter be tied to a stop letter?
2. At which end of the gel does the reader begin, and why?
3. What takes the place of the four lanes in the method of 1986?
4. Why does one strand on the glass not suffice for the camera?
5. Name two ways in which a strand gets out of step.
6. Why does a pore lose count in a row of twelve T?
7. How does a circle make a read more certain?
8. A step keeps 90 percent, and the next one 50 percent. Which part is left? (Chapter 1.)
9. A gel has a band in the lane that got water in place of DNA. What do you do with the other lanes? (Chapter 2.)
10. In each round of copying the number of pieces doubles. How many are there after 5 rounds from one piece? (Chapter 9.)
:::
