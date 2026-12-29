---
title: Three branches from one molecule
---

A list of thirteen names stands down the side of a sheet, and the same thirteen run across the top. In each field stands a number between 0 and 1. Carl Woese and George Fox printed this table in November 1977, on three pages [@woese1977]. It has no photograph and no curve. Few tables in biology have changed so much.

## Let the table speak

The thirteen are as unlike as one could find. There is baker's yeast, *Saccharomyces cerevisiae*, a duckweed, *Lemna minor*, and a line of mouse cells. There are six ribosomes of the bacterial kind, *Escherichia coli* and others, and one of the six comes from the chloroplasts of the duckweed. And there are four microbes that make methane.

@fig:g2-15-table-1977 shows the table with a dark field for a large value. Cover the names with your hand and look only at the pattern. How many groups do you see?

::: figure fig:g2-15-table-1977 {fig=g2-15-table-1977 width=1 alt="A square table of 13 rows and 13 columns with the values of S in each field of the lower half, tinted from white for low to dark for high. Three dark blocks lie along the diagonal: rows 1 to 3, yeast, duckweed and mouse, with values from 0.29 to 0.36; rows 4 to 9, bacteria and the chloroplast, with 0.19 to 0.34; rows 10 to 13, the methane makers, with 0.24 to 0.51. All fields outside the blocks are pale, with values from 0.05 to 0.14."}
Table 1 of the paper of 1977, drawn again as our own chart [@woese1977]. Each number is the share $S$ of two catalogues. Data set `small-subunit-rna`.
:::

There are three blocks. Inside a block no value is below 0.19. Outside the blocks no value is above 0.14. Nothing lies between.

::: example ex:g2-15-block-averages (Averages within and between)
The four methane makers form six pairs, with the values 0.51, 0.25, 0.30, 0.25, 0.24 and 0.32. Their sum is 1.87, and the average is $1.87/6 = 0.31$.

The four methane makers and the six bacteria form $4 \times 6 = 24$ pairs. Their values add up to 2.45, so the average is $2.45/24 = 0.10$.

The three eukaryotes and the four methane makers form 12 pairs with the sum 1.14, so $1.14/12 = 0.095$.

So a methane maker shares three times as much with another methane maker as with a bacterium. And it shares no more with a bacterium than with a mouse.
:::

The last sentence is the news. Methane makers are small and have no nucleus. Everybody had put them among the bacteria. If this were right, the lower left part of the table would have to look like the block of the bacteria. It does not.

::: evidence ev:g2-15-table-1977 (Are the methane makers bacteria?)
*Question.* Do all cells without a nucleus belong to one group by descent?

*Method.* Catalogues of the small ribosomal RNA of thirteen organisms were made and compared pair by pair, with words of six and more letters [@woese1977].

*Control.* When the first film of a methane maker lacked two spots, the work was repeated from new cells, to exclude a swapped tube [@fry2024]. Ten kinds of methane makers were examined in all, and they held together [@fox1977]. The chloroplast is a control of another sort: it lies in a plant, but its RNA goes with the bacteria.

*Result.* Three groups. Inside them $S$ is 0.19 to 0.51, and between them 0.05 to 0.14.

*Rules out.* That living things fall into two groups by descent, one with a nucleus and one without.

*Open.* Which group branched off first. The table gives no order, and the authors say so. In their words the three are "equidistant from one another".
:::

Woese and Fox called the three groups eubacteria, archaebacteria and urkaryotes. They had more to go by than words of RNA. The methane makers have no peptidoglycan in their walls, the net of sugar and protein that makes the wall of a bacterium. They use helper molecules that nobody had seen elsewhere, and one of the common changed letters in their transfer RNA is another one. A single table can mislead. When walls, helpers and RNA point the same way, it is hard to doubt.

## From a table to a tree

::: definition def:g2-15-ribosomal-rna-tree (Tree of ribosomal RNA) {lean="none: a term of biology"}
A **tree of ribosomal RNA** is a [[phylogenetic-tree>|phylogenetic tree]] that is built from the likeness of the ribosomal RNAs of many living things.
:::

How do you draw a tree from a table? The simplest rule is this. Join the two that are most alike. Treat the pair as one, and give it the average of their values with each of the others. Then join the next two, and so on until all hang together. @fig:g2-15-tree-of-thirteen is the result.

::: tree tree:g2-15-thirteen (Thirteen ribosomes on a tree) {data=small-subunit-rna fig=fig:g2-15-tree-of-thirteen}
Source: the 78 values of Table 1 of Woese and Fox [@woese1977]. Method: joining by average likeness, done by this book. There are no support values. We made the same tree from sequences of today, and all thirteen came to the same places [@enasmallrna2026].

::: figure fig:g2-15-tree-of-thirteen {fig=g2-15-tree-of-thirteen width=1 alt="A tree that lies on its side, with its tips on the right. A scale below gives the share S at each join, from 0 at the left to 0.5 at the right. Three groups hang on long branches: yeast with duckweed and mouse, joined at 0.31; four methane makers, joined at 0.26, among them the pair from sludge and cattle at 0.51; and six bacterial ribosomes, joined at 0.21, in which the chloroplast sits beside the cyanobacterium at 0.31. The three groups meet close together, at 0.10 and 0.08."}
:::
:::

Find the chloroplast. It does not sit beside the duckweed in whose leaf it lay. Its nearest neighbour is a cyanobacterium. Volume C1, Chapter 9, told how chloroplasts descend from such cells, by [[endosymbiosis]]. Here you see it in a few letters of RNA: one plant cell with two kinds of ribosome, from two branches of life.

::: pitfall pit:g2-15-likeness-is-not-order (Likeness is not the order of branching)
The tree shows who is like whom. The forks near its root lie at 0.10 and 0.08, too close together to say which came first. And a line that changes fast looks more distant than it is. The authors warned of this themselves: the distances count changes, and they are not times [@woese1977].
:::

## The same table from sequences of today

A film can deceive, and a catalogue read by hand has mistakes in it. So we made the table again from the whole sequences, with the same rule and the same thirteen kinds of organism. The new values follow the old ones closely, with a correlation of 0.97 over the 78 pairs. The three blocks are the same, and no pair from two blocks reaches 0.13.

What would chance give? We shuffled the letters of these RNAs and compared the nonsense. The average share was 0.025, and it seldom rose above 0.05. So the 0.10 between bacteria and methane makers is weak, but it is more than noise. All thirteen have the word UAACAAG at the same place. What remains between the branches is the trace of one common beginning.

## What came later

In 1990 Woese, Otto Kandler and Mark Wheelis gave the branches the names that you know from Volume C1: Bacteria, Archaea and Eucarya [@woese1990]. The old word *archaebacteria* was dropped, since it says "bacteria" of cells that are none.

*Where is the root?* A table of likeness cannot tell. A trick helps. Some genes had already been doubled before the branches parted, so each cell has both copies, and each copy can serve as the outside view for the tree of the other. In 1989 two groups found by this trick that the root lies between the bacteria and the rest. Archaea and eukaryotes are closer to each other than to bacteria [@iwabe1989; @gogarten1989].

*Are there three branches or two?* Newer trees use many proteins and many more kinds of archaea. In them the eukaryotes do not stand beside the archaea. They grow out from among them, close to a group named [[asgard-archaea>|Asgard archaea]] [@eme2023]. Then there would be two first branches, and we come from inside one of them. Many researchers hold this view today, and the debate goes on. Volumes E3 and E11 go into it.

*Is one molecule enough?* The tree of a gene is the history of that gene. Bacteria and archaea hand genes to each other across the branches, so another gene can give another tree. Ribosomal RNA is rarely handed over, and this is one reason why it became the standard. But no tree of one molecule is the whole history of a cell.

::: check chk:g2-15-cover-the-names
An unknown microbe has these shares with numbers 1, 4, 6, 10 and 13 of the table: 0.08, 0.10, 0.11, 0.27 and 0.25. Where does it belong? What would you do next to be sure?
:::

::: check chk:g2-15-two-ribosomes
A leaf cell of the duckweed has ribosomes with a value of 0.36 with a mouse, and others with a value of 0.31 with a cyanobacterium. How can both be right?
:::
