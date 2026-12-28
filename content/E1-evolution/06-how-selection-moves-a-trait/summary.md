---
title: Summary
---

@fig:e1-06-summary holds the chapter on one page.

::: figure fig:e1-06-summary {fig=e1-06-summary width=1 alt="A picture in three rows. Top row, one gene: a bar with the share of A before selection, an arrow, a bar with a larger share; beside it a falling curve for a recessive allele that hides, and two curves that meet where the mixed pair does best. Middle row, one trait: three small fitness curves, a slope, a hill and a valley, with the names directional, stabilising and disruptive. Bottom row, the next generation: two hills with the gap S between all animals and the chosen parents, and a third hill moved by R, the fraction h squared of S."}
Top: the copies of one gene. Middle: the shape of fitness across a trait. Bottom: how far the next generation moves. The curves are drawn for an example.
:::

Selection on one gene is a count of copies. Give each genotype its relative fitness, find the [mean fitness]{.idx} $\bar{w}$ (@def:e1-06-mean-fitness), and count the copies among the survivors. The share of an allele changes by $pq$ times the edge of the allele, divided by the mean fitness (@prop:e1-06-allele-change). Deer mice in pens showed such a change within months (@ev:e1-06-pens, @sec:one-generation-by-hand).

The path over many generations depends on the heterozygote. A recessive lethal allele falls as 1/2, 1/3, 1/4 and so on, fast at first and then ever more slowly, because it hides in carriers (@eq:e1-06-lethal-share, @ev:e1-06-beetles). A helpful recessive allele waits long before it rises (@sec:many-generations).

With [heterozygote advantage]{.idx} neither allele wins (@def:e1-06-heterozygote-advantage). Selection moves the share to a balance and holds it there (@prin:e1-06-balance). Fly populations reached one balance from both sides (@ev:e1-06-flies), and the sickle allele is common where malaria is common (@ex:e1-06-sickle-balance, @sec:heterozygote-advantage).

On a trait with many values, selection has a shape. [Directional selection]{.idx} favours one end, [stabilising selection]{.idx} the middle, and [disruptive selection]{.idx} both ends (@def:e1-06-directional, @def:e1-06-stabilising, @def:e1-06-disruptive). Birth weight in London showed the second shape, and the bills of seedcrackers show the third (@sec:three-shapes-of-selection).

For a trait of many genes you measure parents and young. The [selection differential]{.idx} $S$ is the lead of the chosen parents over the mean of all (@def:e1-06-selection-differential). The heritability $h^2$ is the slope of the young on their parents. It belongs to a population in its conditions and not to one individual (@sec:parents-and-their-young).

The product of the two is the [response to selection]{.idx}: $R = h^2 S$, the [breeder's equation]{.idx} (@prop:e1-06-breeders-equation). A test with bumblebees and a simulation agree with it (@ev:e1-06-bumblebees, @sim:e1-06-breeder). It holds for one generation and fails when its conditions fail, as in red deer (@sec:the-breeders-equation).

Price's equation holds for each table of parents and young (@prop:e1-06-price). It splits the change of a mean into selection, measured by a covariance, and the change from parents to their own young (@sec:prices-equation).

The same steps join a DNA sequence, a coat, an owl and a population, on clocks from one season to thousands of years (@sec:selection-across-scales). No step contains a need or a plan (@sec:selection-wrong-ideas).

## New terms

| Term | Section |
| --- | --- |
| mean fitness | @sec:one-generation-by-hand |
| heterozygote advantage | @sec:heterozygote-advantage |
| directional selection | @sec:three-shapes-of-selection |
| stabilising selection | @sec:three-shapes-of-selection |
| disruptive selection | @sec:three-shapes-of-selection |
| selection differential | @sec:parents-and-their-young |
| response to selection | @sec:the-breeders-equation |
| breeder's equation | @sec:the-breeders-equation |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p$ | share of the allele $A$ in the population | @sec:one-generation-by-hand |
| $q$ | share of the allele $a$ in the population | @sec:one-generation-by-hand |
| $w$ | relative fitness | @sec:one-generation-by-hand |
| $\bar{w}$ | mean fitness of a population | @sec:one-generation-by-hand |
| $t$ | number of generations | @sec:many-generations |
| $z$ | value of a trait | @sec:parents-and-their-young |
| $\bar{z}$ | mean value of a trait | @sec:parents-and-their-young |
| $S$ | selection differential | @sec:parents-and-their-young |
| $h^2$ | heritability | @sec:parents-and-their-young |
| $R$ | response to selection | @sec:the-breeders-equation |
| $d$ | change of a trait from a parent to its young | @sec:prices-equation |

## Recall

::: check chk:e1-06-recall
1. Why do only the ratios of fitness values matter for the share of an allele?
2. When is the factor $pq$ largest, and what does that mean for the speed of selection?
3. A recessive lethal allele has the share 1/4. What are its next three values?
4. What must be true of the three fitness values for selection to hold two alleles?
5. Draw the three shapes of selection from memory, and give one case for each.
6. What are $S$, $h^2$ and $R$, each in one sentence?
7. What are the two parts of Price's equation?
8. From Chapter 2: which three things does natural selection need?
9. From Chapter 5: two clones start in the ratio 1 to 1, and the first has the relative fitness 1.1. What is the ratio after two generations?
10. From Volume G1, Chapter 15: why does a trait of many genes vary smoothly?
:::
