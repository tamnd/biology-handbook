---
title: Summary
---

@fig:f7-09-summary puts the chapter on one page.

::: figure fig:f7-09-summary {fig=f7-09-summary width=1 alt="Four panels. Copy: a tree of lines that doubles from one to eight. Count back: two rising curves with a dashed threshold, and a double arrow between them. Doubt: a gel with a band in the lane of water. Count the dark: a field of bright and dark dots."}
:::

One stretch of DNA in a genome is too little to see and too well hidden to pick out. So it is copied where it lies. DNA polymerase can only lengthen a strand that is there already, and two short primers decide where it begins (@sec:a-needle-that-makes-its-own-haystack).

In the [polymerase chain reaction]{.idx} each cycle parts the strands with heat, lets primers pair, and fills in (@def:f7-09-pcr; @mech:f7-09-first-cycles). After $n$ rounds $2^n - 2n$ of $2^n$ pieces have the right length in both strands: none after round 2, two after round 3 (@ex:f7-09-right-pieces; @sec:three-temperatures-one-cycle).

If each molecule is copied with chance $p$ in each round, $N$ molecules become $N(1+p)^n$ in the mean (@prop:f7-09-expected-copies). Thirty rounds at $p = 0.9$ give less than a quarter of the copies at $p = 1$ (@ex:f7-09-thirty-rounds). With few molecules at the start, luck in the first rounds decides much. At the end comes a plateau (@sec:thirty-doublings).

[Quantitative PCR]{.idx} follows the light in each cycle (@def:f7-09-qpcr). The [quantification cycle]{.idx} is small when there was much DNA (@def:f7-09-quantification-cycle). A factor of ten is 3.32 cycles at $p = 1$, and the slope of a dilution series tells $p$ (@ex:f7-09-tenfold-steps). The message of protein X rises to about ten times and the protein to three (@ex:f7-09-message-of-x; @sec:the-cycle-at-which-it-shows).

One stray molecule becomes a crowd. A lane of water tests the last step, an extraction blank tests the whole way, and dirt on the sample itself needs other questions (@ev:f7-09-old-bone; @sec:one-molecule-from-last-week).

[Digital PCR]{.idx} counts with yes and no (@def:f7-09-digital-pcr). The share of dark wells is $e^{-m}$, so $m$ is minus the logarithm of the share (@prop:f7-09-empty-wells; @ex:f7-09-count-the-dark; @sec:twenty-thousand-tiny-tubes).

The same copying names a plant in a tea bag and a frog in a pond (@ev:f7-09-frog-in-the-pond; @sec:copying-across-scales). Most mistakes with it are mistakes of counting (@sec:copying-wrong-ideas).

## New terms

| Term | Section |
| --- | --- |
| polymerase chain reaction | @sec:three-temperatures-one-cycle |
| quantitative PCR | @sec:the-cycle-at-which-it-shows |
| quantification cycle | @sec:the-cycle-at-which-it-shows |
| digital PCR | @sec:twenty-thousand-tiny-tubes |

## Recall

::: check chk:f7-09-recall
1. Why does DNA polymerase need a primer?
2. Which three things happen in one cycle, and at which kind of temperature?
3. How many pieces with the right length in both strands are there after round 4, from one piece at the start?
4. What do $N$ molecules become in the mean after $n$ rounds with chance $p$?
5. How many cycles apart are two tubes that differ by a factor of ten, at $p = 1$?
6. What does a slope with $p = 1.10$ tell you?
7. What does an extraction blank see that a lane of water does not?
8. Which weak bonds hold the two strands of DNA together? (Volume F2, Chapter 5, Weak forces.)
9. When is a second reading of the same culture no new experiment? (Volume F4, Chapter 4, The unit.)
10. How many base pairs has the genome of baker's yeast, roughly? (Volume F1, Chapter 13, Genomes.)
:::
