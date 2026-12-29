---
title: Packed DNA and open DNA
---

In a bacterium a factor meets DNA that lies nearly bare. In your cells most DNA is wound on spools of protein. About 147 base pairs go round one spool of eight [[histone]] proteins, a [[nucleosome]], and then the thread runs on to the next spool [@luger1997]. DNA with its proteins is [[chromatin]].

A site on the inner side of the thread is hidden by the spool. Its letters are the same as ever, but no finger reaches them. So a cell may hold the right factor and the right gene, and still nothing happens.

How can we see which parts are hidden? Take a cutter that is too large to get between thread and spool. It cuts the DNA where it can get at it, and it leaves the rest.

## An enzyme as a fingertip

The enzyme DNase I cuts DNA at nearly any sequence. In 1976 Harold Weintraub and Mark Groudine gave a little of it to nuclei from chick cells. They stopped the work when only 10 percent of the DNA was gone. Then they asked which genes were in the lost tenth.

::: evidence ev:g2-11-open-globin (The globin genes are easy to cut in red blood cells)
*Question.* Is a gene that a cell uses packed in the same way as a gene that it does not use?

*Method.* Nuclei from red blood cells of the chick and from other cells got a short treatment with DNase I. The remaining DNA was tested for the globin genes [@weintraub1976].

*Control.* The same genes in cells that make no haemoglobin. And in the same red cells another gene, for ovalbumin, a protein of egg white, which no red cell makes.

*Result.* The table shows it. Only one of the pairs lost its gene.

| Nuclei | Globin genes | Ovalbumin gene |
| --- | --- | --- |
| red blood cells | gone early | still there |
| fibroblasts | still there | still there |
| brain | still there | not tested here |

*Rules out.* That the globin genes have a sequence that is easy to cut. The sequence was the same in all three.

*Open.* Whether the packing opens first and the reading follows, or the other way round.
:::

One more result belongs to it. The active genes were not bare. A second enzyme, which cuts between the spools, made the usual pieces of one spool each from globin genes too. So the spools were there, but they held their DNA in a looser way.

## The same region in two kinds of cells

Today the cuts are counted by reading millions of cut ends, and each end is placed on the genome. The result is a flat line with sharp peaks. A peak is a place, some 150 to a few hundred base pairs long, where the thread is open because other proteins have taken the place of a spool.

::: definition def:g2-11-open-chromatin (Open chromatin) {lean="none: a term of biology, and the border is set by a measurement"}
**Open chromatin** is DNA in a nucleus that other proteins can reach. In experiments it is the part that an enzyme such as DNase I cuts easily.
:::

@fig:g2-11-open-chromatin shows real counts from the ENCODE project. The rows are two lines of human cells that grow in flasks. K562 comes from blood-forming tissue, and HepG2 comes from liver. The columns are two regions of the genome.

::: figure fig:g2-11-open-chromatin {fig=g2-11-open-chromatin width=1 alt="On top, a string of beads: at both ends the beads touch, in the middle a stretch of bare thread carries two small coloured proteins, and scissors point to it. Below, four charts in two rows and two columns. The globin region has many peaks in K562 and none in HepG2. The albumin region has a high peak and several low ones in HepG2 and hardly any in K562. The genes are marked as bars under the charts."}
Above: packed and open chromatin, a drawing. Below: how often DNase I cut two regions of human DNA in two kinds of cells, means over 200 base pairs. The bars are the genes, and they are read from left to right. The scale of the globin charts is cut at 100; the highest value is 300 [@thurman2012].
:::

In K562 the globin region has 41 open places in 80,000 base pairs, and in HepG2 it has none. Turn to the albumin region, and the picture turns too: 16 open places in the liver line and 3 in the blood line. It is one genome, open at different pages.

::: example ex:g2-11-share-open (How much of the region is open?)
Each open place on the list is 150 base pairs long.

*Globin region in K562.* $41 \times 150 = 6150$ base pairs, and $6150/80000 = 0.077$, about 8 percent.

*The mean of the counts.* It is 8.25 in K562 and 0.26 in HepG2, so $8.25/0.26 = 32$ times as many cuts.

Even in a cell that uses this region, more than nine tenths of it stay on their spools.
:::

The group of Robert Thurman and John Stamatoyannopoulos did this for 125 kinds of human cells and found about 2.9 million open places. Most of them are open in some kinds of cells only [@thurman2012]. Promoters are often open in many kinds. Enhancers are the part that differs.

## What opens the thread?

Three things that a cell has work here, and none of them has a will.

- *Factors that can hold a site on a spool.* DNA on a spool is not glued. It comes off a little and goes back many times a second. Some factors, GATA1 of red cells among them, can take a site in such a moment or on the outer side of the thread.
- *Machines that move spools.* They are large protein assemblies that use ATP. They slide a spool along, or take it off.
- *Enzymes that change the tails of the histones.* The tails stick out from the spool and carry many positive charges. An acetyl group takes one charge away, and other proteins bind to it. Such changes are called [[epigenetic-mark>|marks]].

A bound factor brings machines and enzymes along, and they free more sites for more factors. A closed region can also hold on to itself, and some packed states pass from a cell to its daughters. One whole X chromosome in each cell of a female mammal is packed away like this, as Volume C1 told. How such states are copied, and how much a mark *causes*, is the subject of Volume G7.

Now be careful with one step. *Open* does not mean *read*. K562 has an open region in front of its globin genes, but it makes the globins of an embryo and a fetus, and hardly any of the adult beta chain. An open place says that something can sit there. It does not say what.

::: check chk:g2-11-which-enzyme
You treat nuclei from the liver of a chick with DNase I until 10 percent of the DNA is gone. Which of these genes do you expect in the lost part: globin, albumin, a gene for actin? Give a reason for each.
:::

::: check chk:g2-11-naked-dna
Before their test, a student takes all proteins off the DNA of red blood cells and then adds DNase I. What happens to the difference between the globin and the ovalbumin genes?
:::
