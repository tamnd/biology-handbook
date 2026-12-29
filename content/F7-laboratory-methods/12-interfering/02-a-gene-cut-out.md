---
title: A gene cut out
---

Two round dishes stand side by side. On the left one, yeast has grown into hundreds of cream-coloured dots, and on the right one there are nine. Both dishes got the same number of cells. The medium in them holds something that stops yeast, unless the cell carries one special gene. The nine dots on the right are cells that have taken up this gene. And if all went well, they have lost another one in exchange.

*What is measured?* Cells that can live in this medium. *What is assumed?* That the mark went to the planned place, and that nothing else in the cell has changed.

::: definition def:f7-12-gene-knockout (Gene knockout) {lean="none: a term of genetics"}
A **gene knockout** is a change in the DNA of a cell after which a chosen gene gives no working product. The change is passed on to all daughter cells.
:::

The word also names the strain or the animal that carries the change.

## The exchange in yeast

Baker's yeast makes it easy, as @fig:f7-12-gene-exchange shows. When a cell takes up a piece of DNA whose ends match a place in its own chromosome, it can swap the two. It uses the same tools with which it mends its broken DNA. In 1983 Rodney Rothstein turned this habit into a method [@rothstein1983].

::: mechanism mech:f7-12-exchange (A gene for a mark)
1. A piece of DNA is made with a *mark* in the middle. The mark is a gene with which a cell can live in a medium that stops all others. The two ends of the piece have the same letters as the DNA left and right of gene X.
2. Inside the cell, each end lies down beside its match in the chromosome.
3. The cell cuts and joins the DNA at the two matches. The mark now stands in the chromosome, and gene X is on the loose piece, which gets lost.
4. On the medium only cells with the mark grow into dots. In their DNA, a stretch from X to its neighbour no longer exists, and a stretch from the mark to the neighbour does.

::: figure fig:f7-12-gene-exchange {fig=f7-12-gene-exchange width=1 alt="Four panels. Panel a: a loose piece with an orange mark between two striped ends, above a chromosome with gene X in blue between the same two ends. Panel b: the ends lie side by side and two crosses join them. Panel c: the chromosome carries the mark, and the loose piece carries X. Panel d: a dish with a few dots, and under it a chromosome with the mark."}
How a gene of yeast is exchanged for a mark. (a) A piece of DNA with matching ends. (b) The ends meet. (c) The exchange. (d) Cells with the mark grow. Not to scale.
:::
:::

In yeast a few dozen matching letters at each end are enough for this [@wach1994]. That made it possible to go through the whole genome. In a first round, 2,026 genes were taken out, one in each strain. Of these, 17 percent could not be missed: without them the cells do not live even in the richest medium [@winzeler1999]. A few years later 96 percent of all genes had been tried [@giaever2002].

## A mouse without a gene

For the mouse the same exchange had to be done in cells that can still become a whole animal. Martin Evans found out how to grow them, and Oliver Smithies and Mario Capecchi how to change a chosen gene [@evans1981; @smithies1985; @thomas1987]. The three shared the Nobel Prize in Physiology or Medicine of 2007.

## Scissors that are told where to cut

A cell repairs its DNA most eagerly where it is broken. So one could wait for an exchange, or one could break the DNA at the chosen place. A pair of molecules from bacteria does this. The protein Cas9 is the pair of scissors. A short RNA, called the *guide*, tells it where. The guide carries about 20 letters. Cas9 opens the DNA here and there, and where the letters of the guide pair with one strand, it cuts both strands [@jinek2012]. A short fixed mark has to stand next to the place as well, and for the usual Cas9 it is the letters GG with one more letter before them. The method is known by the name CRISPR, and Volume S19 tells more about it ([[gene-editing>]]).

@fig:f7-12-cut-and-repair shows what comes next, and this part is the work of the cell.

::: figure fig:f7-12-cut-and-repair {fig=f7-12-cut-and-repair width=1 alt="At the top, Cas9 with its guide RNA sits on a stretch of DNA and has cut both strands. Two arrows lead down. On the left the ends are joined again and two letters are missing, marked in orange. On the right a loose piece with matching ends serves as a pattern, and a planned change stands in the DNA."}
One cut and two ways to mend it. On the left the cell joins the ends, and a few letters can get lost or be added. On the right it copies from a piece with matching ends.
:::

The scissors only cut. If nothing else is there, the cell joins the two ends. It often does so without a fault, and then the scissors cut again. Sooner or later a few letters are lost or added. If a piece with matching ends is there, the cell can use it as a pattern. In baker's yeast this second way works so well that nearly every surviving cell took the piece, when the cut and the pattern came together [@dicarlo2013].

::: example ex:f7-12-out-of-step (Out of step)
A gene is read in groups of three letters. Take a sentence of words with three letters:

THE CAT ATE THE BIG RAT

Lose the C, and read on in groups of three:

THE ATA TET HEB IGR AT

All words after the gap are spoiled. Lose three letters in a row, C, A and T, and only one word is gone:

THE ATE THE BIG RAT

So a loss of 1, 2, 4, 5, 7 or 8 letters puts the reading out of step, and a loss of 3, 6 or 9 does not. If all lengths were equally common, two cuts in three would break the gene.

Real repairs prefer some lengths, so nobody trusts this number. Each strain is read, letter by letter.
:::

Volume F6 calls the step of three the [[reading-frame>]].

## Is the gene gone, and is it only this gene?

A dot on a dish is a promise. Four questions follow, and each has its own test.

| Question | What to look at |
| --- | --- |
| Is the mark in the right place? | copy a stretch that begins in the mark and ends in the neighbour (Chapter 9), or read the letters (Chapter 11) |
| Is the protein gone? | the lane of the strain on a blot is empty (Chapter 2) |
| Is the neighbour unharmed? | measure the product of the gene next door |
| Is all the rest as before? | compare several strains that were made independently |

Genes stand close together in yeast, so the third question matters. Taly Ben-Shitrit and co-workers looked at large collections of results with yeast strains. In 7 to 15 percent of the cases, the change came from the damaged work of a *neighbour* and was put down to the missing gene [@benshitrit2012].

The fourth is worse, because it comes by itself. If a strain without a gene grows a little badly, any daughter with a lucky second change overtakes the others. Xinchen Teng and co-workers studied the collection of yeast strains and found one more changed gene in most of them [@teng2013]. So the strain in the freezer is the parent less one gene, plus whatever has happened since.

::: check chk:f7-12-short-band
A made-up strain lost four letters near the end of gene X. The blot shows no band at 102 kDa and a new band at 85 kDa. Is this a knockout? What do you need to know?
:::

::: check chk:f7-12-one-dot
Dana picks one single dot from the dish, grows a flask of it, and measures it three times. The cells grow slowly. Name two reasons that have nothing to do with gene X.
:::
