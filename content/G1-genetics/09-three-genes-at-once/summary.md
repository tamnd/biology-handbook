---
title: Summary
---

::: figure fig:g1-09-summary {fig=g1-09-summary width=0.95 alt="Two panels. The left panel, headed one distance from two genes and marked with a cross, shows a line with two far-apart genes and a note that the recombination fraction stops at one half and misses double crossovers. The right panel, headed three genes at once and marked with a tick, shows four results: a line with a, c, b for the order; 10 plus 20 map units for the two distances that add; c equals 0.6 for the coincidence; and a small rising curve for the map function. A line below reads short intervals add; a map function corrects a long one."}
:::

Two genes give a distance but no order, because a line with two points has no middle (@sec:the-trouble-with-two-points). A [three-point cross]{.idx} follows three linked genes through one cross: a trihybrid parent to a triple-recessive tester, so that every offspring shows the three alleles it got from the trihybrid (@def:three-point-cross). The offspring fall into eight classes, one for each kind of gamete, and those eight counts carry the order, the two distances and the interference.

Read the eight classes from the ends. The two most common are the parental classes; the two rarest are the [double crossovers]{.idx}, which need a crossover in both intervals at once (@def:double-crossover). The rarest pair names the middle gene: a double crossover swaps the middle gene over and leaves the outer two in place, so whichever gene differs between a double-crossover class and a parental class is the one in the middle (@sec:eight-classes-and-the-order). In the worked cross the order came out $a$, $c$, $b$.

Each interval has a map distance, read as the recombinant fraction across it, with the double crossovers counted in both intervals because they are recombinant in both (@sec:the-two-map-distances). The worked cross gave 10 map units for the first interval and 20 for the second, so $a$ and $b$ are 30 apart. A direct two-gene count of $a$ and $b$ gives less, 27.6, because the double crossovers return the outer genes to their parental pairing and so hide from the count.

Crossovers are not independent: one crossover lowers the chance of another close by, which is [interference]{.idx} (@def:interference). You measure it with the [coefficient of coincidence]{.idx} $c$, the number of double crossovers observed over the number expected under independence, and interference is $1 - c$ (@def:coefficient-of-coincidence). The worked cross had $0.10 \times 0.20 \times 1000 = 20$ expected and 12 observed, so $c = 0.6$ and the interference is 0.4 (@sec:interference-and-coincidence).

Over a long stretch the recombination-frequency lags behind the true distance and never passes one half, because a recombinant needs an odd number of crossovers and the odd and even counts even out. A [map function]{.idx} corrects for the hidden multiple crossovers, turning a frequency into a distance (@def:map-function). The [Haldane function]{.idx} assumes no interference (@mod:haldane-function); the [Kosambi function]{.idx} allows interference and fits real data better over short and middle distances (@mod:kosambi-function). Put the outer frequency 0.276 through them: Haldane gives 40 map units, too far, and Kosambi gives 31, close to the 30 the interval map gave (@sec:map-functions).

Through all of it runs one rule: a map distance counts crossovers. The order, the two distances, the interference and the map-function correction are all readings of how often, and how, crossovers fell between the genes.

## New terms

| Term | Section |
| --- | --- |
| three-point cross | @sec:the-trouble-with-two-points |
| double crossover | @sec:eight-classes-and-the-order |
| interference | @sec:interference-and-coincidence |
| coefficient of coincidence | @sec:interference-and-coincidence |
| map function | @sec:map-functions |
| Haldane function | @sec:map-functions |
| Kosambi function | @sec:map-functions |

## Recall

::: check chk:g1-09-recall
1. Why do two genes give a distance but not an order? What does a third gene add?
2. What is a three-point cross? Why is the second parent a triple-recessive tester?
3. In the eight classes, which two are the parental classes and which two are the double crossovers? Why are the double crossovers the rarest?
4. How do you find the middle gene from the counts, without any arithmetic?
5. Why are the double-crossover classes counted as recombinant in both intervals?
6. The two intervals of the worked cross are 10 and 20 map units. Why does a direct count of the outer two genes give 27.6, not 30?
7. What is interference? What is the coefficient of coincidence, and how do you compute it from the eight counts?
8. In the worked cross, $c = 0.6$. Say in words what that number means for the double crossovers.
9. Why can a recombination-frequency never rise above one half?
10. What is a map function? How do the Haldane and Kosambi functions differ, and when does the difference matter?
:::
