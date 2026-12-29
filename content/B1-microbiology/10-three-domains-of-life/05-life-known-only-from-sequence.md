---
title: Life known only from sequence
---

Fill a glass with blue water from the middle of the Sargasso Sea, far from any coast. It looks empty. A drop on a dish of food gives a few colonies, but a count under the microscope finds many hundreds of times more cells. Chapter 7 calls them the [[unculturable-majority|uncultured majority]]. Who are they?

In 1990 Stephen Giovannoni and co-workers did not try to grow them. They took the cells on a filter, broke them open, and copied one gene out of the mix: the gene of 16S ribosomal RNA. Then they read the copies. They found a group of bacteria that nobody had known, and called it SAR11, after the sea [@giovannoni1990]. There was a branch of the tree with a number and no face.

If a strand of RNA tells who its owner is, then you do not need the owner. You need the strand.

## A name for a branch, a face for a name

Two years later Edward DeLong found archaea in the same way in cool coastal water, far from salt lakes and hot springs. Up to 2 percent of the ribosomal RNA there was theirs [@delong1992].

But is a branch of letters a living thing? A copy in a tube could be an accident, made of pieces of two genes. The test is to find the cell.

::: evidence ev:b1-10-sar11 (Do the letters SAR11 belong to a living cell?)
*Question.* For twelve years SAR11 was known from genes in sea water, and no culture had it. Is there a cell that carries these letters?

*Method.* Michael Rappé and co-workers thinned sea water until each small well got about one cell or a few. They gave them no rich broth, only a liquid with next to no food in it. Then they waited and looked for growth [@rappe2002].

*Control.* The 16S gene of each culture was read and compared with the genes from the sea.

*Result.* Eighteen cultures had the letters of SAR11, and eleven could be kept. The cells are tiny, about 0.01 cubic micrometres, a hundredth part of a cube with sides of one micrometre.

*Rules out.* That SAR11 is an accident of the copying, and that such cells cannot live in a laboratory at all.

*Open.* Most branches known from letters still have no culture.
:::

This group makes up about a quarter of all the ribosomal RNA genes found in sea water, 26 percent in the counts of that time [@rappe2002].

## From a glass of water to a genome

The next step was to read *all* the DNA in the water.

::: definition def:b1-10-metagenomics (Metagenomics) {lean="none: the name of a method"}
**Metagenomics** is the reading of the DNA of all the cells of a sample together, without growing any of them.
:::

Take a thousand different books, several copies of some and one of others. Tear them all into strips of one line, and mix them. Now give the books back. @fig:b1-10-water-to-genome shows how it is done.

::: mechanism mech:b1-10-water-to-genome (How a genome comes out of a sample)
1. The cells are caught on a filter, and their DNA is taken out. It is a mix from all of them.
2. A machine reads millions of short stretches, the *reads*, from places that chance picks.
3. A computer looks for reads whose ends overlap and joins them into longer pieces.
4. It sorts the pieces into heaps. Pieces of one genome turn up equally often, and they have the same habits in their letters, such as the share of G and C. A heap that holds nearly all the genes a cell needs, each once, is called a genome of the sample.

::: figure fig:b1-10-water-to-genome {fig=b1-10-water-to-genome width=1 alt="A strip of four panels. Panel a: a drop of water with cells of three kinds, rods, balls and bent rods, in three shades. Panel b: many short lines in the three shades, mixed and in all directions. Panel c: short lines that overlap in steps, and below them one longer line for each group. Panel d: three heaps of longer lines, sorted by shade, and one heap closed to a ring."}
From a sample to a genome. The shades stand for three kinds of cells. The computer does not see the shades. It has to find the heaps from the letters. This is a drawing.
:::
:::

In 2004 Gene Tyson and co-workers did this with the slime on acid water in a mine. Few kinds of cell live there. They got two genomes nearly whole and parts of three others [@tyson2004]. In the same year Craig Venter and co-workers found, in the water of the Sargasso Sea, 1.045 billion letters, each counted once, from at least 1,800 kinds of cell [@venter2004].

::: example ex:b1-10-sargasso (Did they get 1,800 genomes?)
Share the letters out evenly:
$$ \frac{1.045 \times 10^{9}}{1800} = 5.8 \times 10^{5} . $$
That is 580,000 letters for each kind. The rod from the sludge has 1,751,377. So on average there is about a third of a genome for each, and in truth much for the common kinds and scraps for the rare ones.

*What helps?* Read more. Say the reads cover each place $c$ times on average, and chance picks the places. Then a given place is missed with the chance $e^{-c}$. For a common cell with $c = 8$ this is
$$ e^{-8} = 0.000335 , $$
or 335 letters in a genome of a million. For a rare one with $c = 0.5$ it is
$$ e^{-0.5} = 0.607 , $$
so most of the genome is missing.
:::

## What came out of the mud

In 2015 Christopher Brown and co-workers got 8 whole and 789 rough genomes from one group of bacteria that had hardly been noticed. It covers more than 35 phyla, perhaps over 15 percent of all the bacteria. The cells have small genomes and lack the genes to make many of their own building blocks, so most of them probably need neighbours. Why had they been missed? Their 16S genes have odd letters, and the usual tools that fish for the gene pass many of them by [@brown2015].

A tree of 2016 shows the result. Most of its large branches have no culture at all, and all animals, plants and fungi together are a twig at one side [@hug2016]. By one count about 85 percent of the breadth of the tree of bacteria and archaea belongs to groups that nobody has grown [@hedlund2022].

## What a genome does not tell

Such a genome is a claim: these pieces belonged together in one kind of cell.

*It can be mixed.* A piece of a neighbour can land in the wrong heap. Such a mistake can put a gene of one domain into a cell of another, and Section 6 has a case.

*It gives genes and not deeds.* A gene for eating sugar shows what a cell may do. Whether it does so, how fast and with whom, the letters do not say. They hardly tell how the cell looks.

We began with cells that had a shape and no known kin. Now we have the opposite.

So people go on trying to grow them. One of these attempts took twelve years, and it is the start of the next section.

::: check chk:b1-10-gene-without-cell
You find a new 16S gene in pond water. Name one thing that you now know about its owner, and two that you do not.
:::
