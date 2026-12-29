---
title: Counting by sequence
---

A small tube on the bench holds a clear drop. It is what remains of a filter with the cells of a lake: the filter was shaken with beads until the cells broke, and everything but the [[dna>|DNA]] was washed away. No cell is left in the drop. And still somebody will read from it which bacteria lived in the lake, and how many.

The trick rests on one gene. Every cell builds proteins with a [[ribosome]], and one part of it, the 16S ribosomal RNA, is made after a gene that every bacterium has (Volume G2 tells more). Some stretches of this gene are nearly the same in all bacteria, and others differ from kind to kind. The same stretches serve as a handle for copying the gene out of any DNA. The other ones serve as a name tag.

## Two numbers from one drop

There are two ways to use the gene, and they answer different questions.

*Read the name tags.* Copy the gene from the drop, read some tens of thousands of the copies, and sort them by kind. This gives shares: 30 percent of the reads belong to this kind, and 2 percent to that one. Chapter 10, "Three domains of life", tells what this way has found.

*Count the genes.* Share the drop out into many tiny droplets, and let the gene be copied in each ([[polymerase-chain-reaction>|PCR]], in Volume F7). A droplet that got at least one gene lights up. A droplet without one stays dark. Now the empty plate of section 3 comes back.

::: example ex:b1-07-dark-droplets (Counting with dark droplets)
A machine makes 20,000 droplets of a nanolitre each [@hindson2011]. The liquid is our pond DNA, ten times thinned. Afterwards 15,580 droplets are dark. The number is made up.

*The dark share* is $15\,580/20\,000 = 0.779$.

*The mean.* A share $e^{-m}$ is dark when the mean is $m$ genes in a droplet. So the mean is $-\ln 0.779 = 0.25$.

*Back to the cup.* That is 0.25 genes in a nanolitre, or 250,000 in a millilitre of the thinned liquid. Ten times as much makes 2,500,000 copies in each millilitre of the cup.
:::

So the fifth answer is 2,500,000. It is more than twice the number of cells that we saw on the grid. How can there be more genes than cells?

## One cell, several copies

A bacterium can carry the 16S gene more than once. *E. coli* has seven copies in its genome [@asai1999]. In the genomes that Steven Stoddard and co-workers have gathered, bacteria have from 1 to 15 [@stoddard2015]. So a count of genes is not a count of cells, and a share of the reads is not a share of the cells.

::: example ex:b1-07-four-kinds (Four equal kinds that do not look equal)
A made-up mixture holds four kinds of bacteria, 100 cells of each (@fig:b1-07-sequence-count). They carry 1, 2, 4 and 7 copies of the gene.

*Copies.* 100, 200, 400 and 700, which is 1,400 together.

*Shares of the reads.* 7, 14, 29 and 50 percent.

*The way back.* Divide each share by the number of copies, and all four are equal again. That works for kinds whose genome is known. For a kind that nobody has in culture the number is a guess from its relatives.
:::

::: figure fig:b1-07-sequence-count {fig=b1-07-sequence-count width=1 alt="A drawing in three columns. Left column, the cells: four rods in four shades, marked kind 1 to kind 4, with 1, 2, 4 and 7 small bars inside for the gene copies. Middle column, a stacked bar for the cells: four equal parts of 25 percent. Right column, a stacked bar for the reads: 7, 14, 29 and 50 percent. Lines join the borders of the parts in the two bars."}
Equal numbers of cells and unequal numbers of reads. The bars in the cells are copies of the 16S gene. The mixture is made up. The numbers of copies lie in the range of real bacteria.
:::

## Where the error comes in

The number of copies is one error. How large are the others? You can find out only when you know the truth beforehand. So people mix known bacteria in known amounts, send the mixture through all the steps, and compare.

::: evidence ev:b1-07-known-mixtures (Which step bends the shares most?)
*Question.* A sample goes through breaking the cells open, copying the gene, and reading. Which step changes the shares most?

*Method.* Known mixtures of up to seven kinds of bacteria were made in three ways: from whole cells, from DNA that was already pure, and from copies of the gene. Michael McLaren, Amy Willis and Benjamin Callahan worked out for each pair of kinds how far their ratio was off [@mclaren2019].

*Control.* The mixtures of copies went through the reading step and nothing else. The mixtures of DNA went through copying and reading. So the difference between two sets belongs to one step.

*Result.* For whole cells a ratio was off by a factor of 5.6 on average, and by 29 in the worst pair. For pure DNA it was 2.7, and for copies 1.2.

*Rules out.* That the reading machine is the main trouble. Most of the error arises before it, above all where cells are broken open. Some cells have a tough wall and keep their DNA.

*Open.* The error was much the same in each mixture, so one could correct it. For a lake with thousands of unknown kinds nobody can mix the truth beforehand.
:::

Three more errors have no parallel on a plate.

*Guests.* DNA is everywhere, in the water of the laboratory and in the kits too. Susannah Salter and co-workers thinned a pure culture of one known bacterium in steps of ten, from about a hundred million cells to a thousand, and had it sequenced at three institutes. In the thick samples they found the bacterium that they had put in. In the thinnest ones most of the reads belonged to guests from the kits [@salter2014]. So a sample with few cells needs an empty sample beside it, taken through all the steps.

*Ghosts.* DNA can outlast its cell. Paul Carini and co-workers treated soils so that only DNA inside whole cells could be read. On average 40 percent of the DNA of soil bacteria and fungi was not in whole cells [@carini2016].

*Shares hide amounts.* Reads tell which part of the whole a kind has, and nothing about the size of the whole.

::: example ex:b1-07-share-and-amount (Which kind has grown?)
Made-up numbers. In spring a pond has 800,000 cells of kind A and 200,000 of kind B in a millilitre. In summer it has 80,000 of A, and still 200,000 of B.

*What the reads say* (one copy each). In spring A has 80 percent and B 20. In summer A has $80/280 = 29$ percent and B 71.

*The truth.* B has not changed at all. A has shrunk to a tenth. To see it you need one more number, the cells in a millilitre, and you have learned how to get it.
:::

Doris Vandeputte and co-workers did this for stool samples of healthy people. The number of microbial cells in a gram differed up to ten-fold between persons [@vandeputte2017].

## Five answers, one cup

Now lay the five answers side by side.

::: compare cmp:b1-07-five-answers (One cup of pond water, counted in five ways, with made-up numbers)
| | In a millilitre | What was counted | What it does not see |
| --- | --- | --- | --- |
| Grid | 1,200,000 | everything that looks like a cell | whether it lives; cells hidden in the filter |
| Two dyes | 780,000 | cells with a whole membrane | whether they can divide |
| Plate | 4,000 | whatever starts a colony on this food in this time | dead, resting, slow and hungry cells; the size of clumps |
| Light | fewer than 10,000,000 | how much light is thrown aside | small numbers; what the particles are |
| Gene copies | 2,500,000 | copies of one gene | how many cells they come from; whether these live |
:::

No line of the table is wrong. Try to go from one to the next. Take the 1,200,000 cells and leave out those with a torn membrane: 780,000. Leave out those that rest, that are slow, that hate the food, or that landed in a clump: 4,000. Go back to all the cells, and give each about two copies of the gene: 2,500,000.

So which of Razumov's two numbers is the number of bacteria in the pond? If you ask how much living matter hangs in the water, take the million. If you ask how many cells of the kind that likes this food and grows in two days are there, take the three thousand. "The number of bacteria" is half a sentence. The other half is the way of counting.

::: check chk:b1-07-five-again
Which of the five numbers would change if somebody boiled the cup and let it cool before the counting? Say for each whether it falls, stays or could go either way.
:::

One cup was enough to get lost in. How do these numbers look from a glass of drinking water to a spoon of yoghurt?
