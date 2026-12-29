---
title: The genes a species shares
---

Go back to the rice roll. A gene for cutting porphyran sits in a bacterium of the sea and in one of the gut. Why should we believe that it moved? There are two other explanations. The gene could have been in the common ancestor of the two and have been lost by all the relatives in between. Or it could have arisen twice.

The letters decide. If two species inherited all their genes from a common ancestor, the genes have been apart for the same time, and they differ to a similar degree. When most genes of two species differ widely and one gene hardly at all, this one has been apart for a shorter time. It crossed over later. This is the case of the porphyran gene [@hehemann2010]. On which of the three ways it crossed is not known.

## Neighbours count more than cousins

Is this one gene a rule? Chris Smillie and co-workers compared the genomes of 2,235 bacteria pair by pair [@smillie2011]. They searched for stretches that are more than 99 percent the same in species that are otherwise far apart. They found 10,770 such genes.

Then they asked what kind of bacteria share them. Bacteria that live with humans had 25 times as many recent transfers with each other as bacteria from other places. Where they live counted more than how closely two species were related, or on which continent they were collected.

That is what the three ways lead you to expect. Free DNA drifts a short way before it falls to bits, a phage has to find a cell, and a pilus is a thousandth of a millimetre long. Who lives side by side exchanges.

## Four gates

Arriving is one thing and staying is another. @cmp:b1-09-gates lists what a gene from another species meets.

::: compare cmp:b1-09-gates (What stands between a foreign gene and a new home)
| | What stops the gene | How some genes pass |
| --- | --- | --- |
| getting in | a phage fits only certain cells, and many cells take up no free DNA | plasmids that enter many kinds of cells |
| surviving | enzymes cut DNA that lacks the marks of the cell | pieces with few cutting places, or many pieces at a time |
| staying | the letters differ too much to take the place of a stretch of the circle | plasmids are copied by themselves and need no such exchange |
| working | the product disturbs the cell, or the gene is never read | genes that work by themselves, with switches that the new cell can read |
:::

None of these gates is shut fully: they lower the number of transfers and do not end them [@thomasnielsen2005].

The third gate has been measured. Marin Vulić and co-workers crossed relatives of *E. coli* and found that the exchange falls off steeply and evenly as the letters differ more [@vulic1997]. And the fourth was tested by a machine. To read a genome, people used to cut it in pieces and grow each piece in *E. coli*. Pieces that never grew left gaps. Rotem Sorek and co-workers used this waste as an experiment: 246,045 genes from 79 species had been offered to *E. coli* [@sorek2007]. For some genes every trial had failed. Their products harm the new host, often because they were made in too large an amount. Among them are genes for parts of the ribosome.

So a gene for one enzyme that cuts one sugar travels well. A part of the ribosome has to fit about fifty other parts, and it seldom travels.

::: example ex:b1-09-genes-come-and-go (How much comes in, how much stays)
Jeffrey Lawrence and Howard Ochman searched the genome of K-12 for genes with foreign letters [@lawrence1998]. By their count 755 of 4,288 genes had come in since the line of *E. coli* parted from that of *Salmonella*, about 100 million years ago.

*Share.* $755/4288 = 0.176$, so more than one gene in six.

*Rate.* They estimate that 16,000 base pairs come in and stay for some time in each million years. In 100 million years this gives $100 \times 16000 = 1.6 \times 10^6$ base pairs, a third of the genome.

*So where is it?* Most of it was lost again. Genes come and go, and those that make no difference go first.

*What is uncertain.* The method misses old guests, which have come to look like the rest. Read the numbers as a size and not as a count.
:::

## Twenty genomes of one species

If genes come and go, two strains of one species need not have the same genes. How different can they be? Marie Touchon and co-workers put 20 genomes of *E. coli* and its closest kin side by side [@touchon2009]. On average a genome had 4,721 genes. But only 1,976 genes were in all twenty. All together they had 17,838, and @fig:b1-09-pangenome draws them.

::: figure fig:b1-09-pangenome {fig=b1-09-pangenome width=1 alt="Two blocks of small squares, where each square stands for 50 genes. Left, one genome of 4,721 genes: 94 squares, 40 dark for genes that all 20 genomes have, 45 with a line for genes of some genomes, and 9 white for genes of this genome only. Right, all genes of 20 genomes, 17,838 genes: 357 squares, 40 dark, 136 with a line for genes in 2 to 19 genomes, and 181 white for genes in one genome only."}
Each square stands for 50 genes. Left: an average genome of the study. Right: all genes that were found in the 20 genomes. Drawn from the counts in the paper [@touchon2009]. The nine white squares at the left are the mean of the twenty.
:::

::: definition def:b1-09-pangenome (Pangenome) {lean="none: a definition that depends on a sample of genomes and on a rule for counting two genes as the same"}
The **pangenome** of a group of genomes is the set of all genes that are found in at least one of them. The genes that all of them have are the *core*.
:::

Hervé Tettelin and co-workers brought the idea into use in 2005 [@tettelin2005]. A small example shows how to count.

::: example ex:b1-09-three-genomes (A pangenome on one line)
Three made-up genomes hold these genes. Genome 1: a, b, c, d, e. Genome 2: a, b, c, f, g. Genome 3: a, b, d, h.

*Pangenome.* Every letter that occurs: a, b, c, d, e, f, g, h. That makes 8.

*Core.* In all three: a and b. That makes 2.

*In one only.* e, f, g and h. That makes 4. The other two, c and d, are in two genomes each.

*The real count in the same way.* Core $1976/17838 = 0.11$ of the pangenome. In one genome only $9054/17838 = 0.51$. The rest, $17838 - 1976 - 9054 = 6808$ genes, is in 2 to 19 genomes. But of *one* genome the core is $1976/4721 = 0.42$.
:::

Two people have nearly the same list of genes and differ in the letters of their alleles. Two strains of *E. coli* differ in the list itself. The strain in your gut may have a thousand genes that K-12 lacks.

## The number that does not stand still

How many genes does the species have, then? There is no fixed answer, for the count grows with each genome that you add. In 2020 the same group had 1,294 genomes [@touchon2020].

| | 20 genomes (2009) | 1,294 genomes (2020) |
| --- | --- | --- |
| all kinds of genes | 17,838 | 75,890 |
| in every genome | 1,976 | 295 |
| in at least 99 of 100 genomes | not counted | 2,486 |
| in one genome only | 9,054 | 33,705 |

The core got smaller, from 1,976 to 295. *E. coli* did not lose genes in eleven years. With 1,294 genomes, a gene is thrown out of the core when it is broken or badly read in a single one. So the authors also count the genes that at least 99 of 100 genomes have. The two studies used different rules for "the same gene", so compare their size and not each digit.

Which genes of the pangenome help their owner, and which are only passing through? For most of them nobody knows.

What does all this do to the tree of life? The core genes, above all those of the ribosome, are handed down from mother to daughter and seldom travel. A tree can be drawn with them, and Chapter 10 does so. The other genes run across it from branch to branch. So a strain has a place in a tree, and it has a collection of tools that is partly borrowed.

::: check chk:b1-09-inherited-or-moved
Two species differ in about 30 letters of 100 in most of their genes. In one gene they differ in 1 of 100 (made-up numbers). Which explanation fits, and what would you look at next?
:::

::: check chk:b1-09-more-genomes
You add a genome to a collection. Can the pangenome get smaller? Can the core get larger? Give the reason.
:::
