---
title: Summary
---

@fig:f5-12-summary holds the three results of the chapter.

::: figure fig:f5-12-summary {fig=f5-12-summary width=1 alt="Panel a, a count at rest: a box with an arrow in marked k and an arrow out marked g n, above a small hill of bars. Panel b, a small flock: three stepped lines from one start, one of which ends at zero, and the formula d over b to the power n 0. Panel c, chance and growth: a tree of cells with one early branch filled."}
The chapter in three pictures. (a) Steps up and down by chance give a hill with a variance equal to its mean. (b) A small flock can end although births are above deaths. (c) Growth multiplies what an early accident began.
:::

Two genes with the same switch in one cell of *E. coli* give unequal light. The own part of the noise is luck at the gene, and the shared part is a difference of the whole cell (@ev:f5-12-two-colours). The two parts add as squares, and both were larger when the cell made less protein (@sec:two-colours-in-one-cell).

In a model with luck each arrow is a chance. In a short time $dt$ the count goes up with chance $k\,dt$ and down with chance $g\,n\,dt$ (@mod:f5-12-birth-and-death). This luck of single births and deaths is [demographic stochasticity]{.idx} (@def:f5-12-demographic-stochasticity). The mean over many cells still obeys the smooth equation (@sec:chance-steps-of-a-count).

At rest the hops up and down balance at each edge. This gives the [Poisson distribution]{.idx} with the mean $m = k/g$ and a variance of $m$ too (@law:f5-12-poisson). The relative spread is $1/\sqrt{m}$. Steady genes of yeast have a ratio of variance to mean near 1, and genes that answer to galactose have about 9 to 14 (@sec:the-spread-of-a-count-at-rest).

The [Gillespie algorithm]{.idx} plays one possible history (@alg:f5-12-gillespie). One random number says when the next step comes, $w = -\ln u/a$. A second one says which step it is, by the share of its rate (@sec:the-method-of-gillespie).

A population with birth rate $b$ above death rate $d$ still dies out by luck with the chance $(d/b)^{n_0}$ (@law:f5-12-extinction). With the rates of the black robin this is 0.83 for one female and 0.003 for thirty. Luck that meets all animals at once is not in the formula (@sec:dying-out-by-bad-luck).

Ten colonies of beans show the same on a table: the mean stays near the start, and some colonies are empty (@sec:a-colony-of-beans).

When chance meets growth, an early accident becomes a large one. Early mutations are rare and leave many mutants, so a few cultures hold nearly all of them (@est:f5-12-jackpot-ratio). A ratio of variance to mean far above 1 is a sign of bunches (@sec:early-luck-makes-jackpots).

The same rule runs from the message to the island, and only the time of one step differs (@sec:small-numbers-across-scales).

A mean may describe none of the cases behind it, and a growing population is not safe (@sec:wrong-ideas-about-small-numbers).

## New terms

| Term | Section |
| --- | --- |
| noise | @sec:two-colours-in-one-cell |
| demographic stochasticity | @sec:chance-steps-of-a-count |
| Poisson distribution | @sec:the-spread-of-a-count-at-rest |
| burst | @sec:the-spread-of-a-count-at-rest |
| Gillespie algorithm | @sec:the-method-of-gillespie |

## Symbols

| Symbol | Meaning |
| --- | --- |
| $t$ | time |
| $n$ | number of things that are there now |
| $k$ | number of things made in one unit of time |
| $g$ | rate of loss for each one |
| $m$ | mean number at rest, $k/g$ |
| $p(n)$ | chance to find $n$ things |
| $a$ | rate at which anything happens |
| $w$ | waiting time to the next event |
| $u$ | random number between 0 and 1 |
| $b$ | birth rate for each individual |
| $d$ | death rate for each individual |
| $q$ | chance that the line of one individual dies out |

## Recall

::: check chk:f5-12-recall
1. What is demographic stochasticity?
2. A count is made at the rate $k$ and lost at the rate $g$ for each one. What are the chances of a step up and of a step down in a short time $dt$?
3. How are the variance and the mean of such a count related at rest?
4. Which share of the cells holds no copy?
5. Which two questions does the Gillespie algorithm ask in each round?
6. How does the chance to die out depend on the number of individuals at the start?
7. How do two colours in one cell separate two kinds of noise?
8. Why do a few cultures of bacteria hold nearly all the mutants?
9. At which level does a rate equation with steady making and proportional loss come to rest? (Chapter 3.)
10. What does a rate equation say? (Chapter 3.)
11. What happens to the growth for each head when a population comes near its upper limit? (Chapter 4.)
:::
