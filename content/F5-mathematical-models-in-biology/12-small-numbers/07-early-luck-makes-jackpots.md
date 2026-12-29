---
title: Early luck makes jackpots
---

In 1943 Salvador Luria and Max Delbrück published a puzzling table of counts. They grew twenty small cultures of bacteria from a few cells each and counted the mutants of one kind in each culture. In eleven of the twenty there was none. The others held 1, 1, 3, 5, 5, 6, 35, 64 and 107 [@luria1943]. Three cultures held 206 of the 227 mutants, and all had been treated alike.

Volume E1 tells what this showed about mutation. Here we ask the question of this chapter: which kind of luck makes such a table?

## Two tables of counts

Luria and Delbrück had a second table. They took ten samples from *one* large culture and counted the mutants in each: 14, 15, 13, 21, 15, 14, 26, 16, 20 and 13 [@luria1943]. Do the test of @sec:the-spread-of-a-count-at-rest on both and divide the variance by the mean.

| Counts | Mean | Variance | Variance / mean |
| --- | --- | --- | --- |
| Ten samples of one culture | 16.7 | 18.2 | 1.1 |
| Twenty cultures | 11.4 | 752 | 66 |

In the samples each mutant lands in one tube or another by itself, and the ratio is near 1. The twenty cultures have a ratio of 66, so their mutants must come in bunches. Where do the bunches come from, if a mutation happens in one cell at a time?

## An early mutant has many daughters

They come from growth. A cell that divides makes two, then four, then eight. A mutation that happens in the last round makes one mutant. The same mutation ten rounds before the end makes $2^{10} = 1024$ of them. @fig:f5-12-jackpot-trees shows two small cultures with one mutation each.

::: figure fig:f5-12-jackpot-trees {fig=f5-12-jackpot-trees width=1 alt="Two trees of dividing cells, each from one cell at the top to sixteen cells in the fifth row. Panel a, a late mutation: one cell in the last row is filled, and a star marks its birth. Panel b, an early mutation: a cell of the second row is filled, with a star beside it. All its daughters are filled, so eight of the sixteen cells in the last row are mutants."}
One mutation in each culture, at the star. (a) The mutation comes in the last round and leaves 1 mutant among 16 cells. (b) It comes three rounds sooner and leaves 8. This is a drawing.
:::

An early mutation leaves many mutants, but it is rare, because there are few cells early on. Do these two effects balance? Let a culture grow by doubling to its final size. Suppose that one new mutation is expected in the last round, when half of all the divisions happen. In the round before there are half as many cells, so 1/2 is expected, and each such mutant has become 2.

| Rounds before the end | Mutations expected | Mutants from each | Added to the mean | Added to the variance |
| --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 1/2 | 2 | 1 | 2 |
| 2 | 1/4 | 4 | 1 | 4 |
| 3 | 1/8 | 8 | 1 | 8 |
| 9 | 1/512 | 512 | 1 | 512 |

Each round adds the same to the mean, for the rare early rounds count as much as the common late ones.

For the last column, recall the Poisson rule. The number of mutations in one round is a count of independent events, so its variance equals its mean. If each event makes $s$ mutants, every count is multiplied by $s$, and the variance by $s^2$. Three rounds before the end this gives $1/8 \times 8^2 = 8$. So nearly all of the variance comes from the early rounds.

::: estimate est:f5-12-jackpot-ratio (Variance over mean after ten rounds)
Add the rows for ten rounds, from 0 to 9 rounds before the end. The mean is 10. The variance is $1 + 2 + 4 + \dots + 512 = 1023$. The ratio is $1023/10 = 102$. A count of single events would have the ratio 1.
:::

In this model all cells divide in step, no cell dies, and a mutant divides as fast as the others. The rate of mutation was chosen to make the table simple. The model explains why the ratio is far above 1, and 102 is no prediction for the cultures of 1943.

## Most cultures and the mean

The mean of the ten rounds is 10 mutants, and a typical culture has far fewer. The expected number of mutations in all ten rounds is $1 + 1/2 + 1/4 + \dots$, which is nearly 2. So a share $e^{-2} = 0.14$ of the cultures has none at all.

In the cultures of Luria and Delbrück the share was 11 of 20, or 0.55. Set $e^{-m} = 0.55$, and you get $m = -\ln 0.55 = 0.60$ mutations in a culture. So the empty cultures lead to the rate of mutation [@luria1943].

::: check chk:f5-12-mean-of-jackpots
The mean of the twenty cultures is 11.4. How many of the twenty hold between 8 and 15 mutants? What does this tell you about the mean as a description?
:::

## One question for each table of counts

For any table of counts, divide the variance by the mean and read the result as a clue.

- *Near 1.* The events may come one at a time and independently, as the messages of a steady gene do.
- *Far above 1.* Something comes in bunches, or the units differ in something that they share. Bursts of messages, litters of animals, early mutants and unequal cells all do this.
- *Far below 1.* Something keeps order, as for the number of chromosomes in a cell.
