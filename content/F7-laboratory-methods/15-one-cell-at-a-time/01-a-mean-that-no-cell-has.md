---
title: A mean that no cell has
---

Two tubes stand in a rack. Both hold yeast, and both give 505 units of green light for each cell. In the first tube every cell has about 505. In the second, half of the cells have 1,000 and the other half have 10. No meter that looks at the whole tube can tell them apart.

The difference is not small. The first tube says: this gene can be turned up and down like a lamp with a dial. The second says: each cell is on or off, and there is nothing between.

## A switch in baker's yeast

Baker's yeast (*Saccharomyces cerevisiae*) lives on glucose when it can. When there is galactose and little glucose, it turns on a set of genes for the new sugar. The first of them is called *GAL1*. How does a culture get from off to on when the amounts of the two sugars change step by step? Stephen Biggar and Gerald Crabtree measured it in both ways [@biggar2001].

::: evidence ev:f7-15-all-or-none (Does each cell turn up slowly, or do more and more cells turn on?)
*Question.* A culture of yeast gets galactose with less and less glucose beside it, and its *GAL1* gene works more and more. What does the single cell do?

*Method.* The switch of *GAL1* was joined to the gene of the green fluorescent protein. The light of at least 10,000 cells of each culture was measured, one cell after another [@biggar2001]. Beside it the group measured the product of the switch in whole cultures.

*Control.* Cells without the gene of the glowing protein. They show how much light a yeast cell has of its own.

*Result.* The whole cultures gave a smooth rise, at least 500-fold in the end. The single cells gave two peaks, one dark and one bright. With less glucose the bright peak did not move much. It grew, and the dark one shrank.

*Rules out.* A dial. If each cell turned up slowly, there would be one peak that walks to the right.

*Open.* Why on or off, with nothing between? In yeast that lacks one protein of this chain, Gal80, the same method showed one peak that walks. So the method can see a dial when there is one, and the two peaks belong to the way these cells are wired.
:::

A strain in which the peak walks is a [[positive-control|positive control]] for the other answer. Without it a doubter could say that the machine always makes two peaks.

In 1957 Aaron Novick and Milton Weiner gave a paper on the bacterium *Escherichia coli* a title that has become a common phrase: enzyme induction "as an all-or-none phenomenon" [@novickweiner1957].

## Reading a chart of cells

The right side of @fig:f7-15-opening-plate is the kind of chart in which such data are shown, a *histogram*. The line across the bottom gives the light of a cell. The height tells how many cells have about this light. Two things need a second look.

The scale goes in factors: from 1 to 10, from 10 to 100. The light of cells often differs a thousandfold, and on a scale with equal steps all dark cells would lie on one spot at the left edge.

And the dashed line for the mean, 505, lies close to the bright peak, though the middle of the picture is at 100. The bright cells give nearly all of the light, so they rule the sum.

## What the mean becomes in a mixture

::: derivation der:f7-15-mixture (The mean of two kinds of cells) {lean="none: the mean of a mixture, one line of algebra"}
Let a share $p$ of the cells be bright, each with the light $h$. The other cells, a share $1 - p$, have the light $l$. In a culture of $N$ cells the light adds up to
$$ N p\, h + N (1 - p)\, l. $$
Divide by the number of cells, and $N$ falls out:
$$ m = p\,h + (1 - p)\,l. $$ {#eq:f7-15-mixture}
Solve this for the share:
$$ p = \frac{m - l}{h - l}. $$ {#eq:f7-15-share}
:::

In words: the mean slides from the dark value to the bright one as the share of bright cells grows. The path is a straight line. So a smooth rise of the mean is what a culture of switches gives.

::: example ex:f7-15-three-means (Three cultures, two kinds of cells)
Take our made-up cells, dark with $l = 10$ and bright with $h = 1000$. With one bright cell in ten the mean is
$$ 0.1 \times 1000 + 0.9 \times 10 = 109. $$
With four in ten it is $0.4 \times 1000 + 0.6 \times 10 = 406$, and with six in ten it is 604. The mean goes from 109 to 604 and no cell has changed its brightness. There are more bright cells.

The *median* is the value of the cell in the middle of the row when all cells are lined up by their light. In the first two cultures the middle cell is dark, about 10. In the third it is bright, about 1,000. So the median jumps a hundredfold between 40 and 60 percent. It is a good number for one peak, and a poor one for two.
:::

@eq:f7-15-share works only when you know $h$ and $l$, and a whole tube does not tell them. A mean of 505 can be half of the cells at 1,000, or all cells at 505, or one cell in ten at nearly 5,000. To choose, you must see the cells one by one. After that you may use the mean again, for you know what it stands for.

## The same trap elsewhere

A culture of yeast grows, and you measure its DNA. The mean says one and a half sets of chromosomes in a cell. Before a cell copies its DNA it has one set, and afterwards two. Few cells are caught at one and a half. The mean tells how the time of the cell cycle is shared out, and not what a cell looks like.

Time hides in a mean as well. A blot of a culture shows a band that grows for two hours. It may be that each cell makes the protein slowly. It may also be that each cell makes it within ten minutes, one cell early and the next one late. The band looks the same.

What do you ask when a paper shows one bar for a million cells? Ask whether the claim is about the culture or about the cell. "The culture made three times more of the enzyme" needs no single cells. "The cells respond weakly" does.

::: check chk:f7-15-half-the-light
A culture has a mean of 208 units. Its bright cells have 1,000 and its dark ones 10. Which share of the cells is bright?
:::

::: check chk:f7-15-one-peak
A gene is turned on more and more. In each step the histogram has one peak, and the peak lies farther to the right. What does the single cell do? Would the mean of the whole culture have misled you here?
:::
