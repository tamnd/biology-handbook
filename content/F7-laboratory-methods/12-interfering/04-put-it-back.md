---
title: Put it back
---

The radio whistles, and you are unsure. Was it part 7? Or did you bend a wire with the screwdriver? Put part 7 back. If the music returns, it was the part. If the whistle stays, it was you.

The same test works for cells.

::: definition def:f7-12-rescue (Rescue experiment) {lean="none: a term of genetics"}
In a **rescue experiment** a working copy of the missing gene is given to the cells that lack it. The gene is said to rescue the cells when what was lost comes back.
:::

## Four bars

The strain without the gene of X does not become tolerant to heat. Now give it the gene again. In yeast this is often done with a small ring of DNA that the cell keeps beside its chromosomes and copies along with them. Such a ring is called a plasmid, and it is the carrier of the gene.

With the gene the cells get a good deal more: the ring, the mark on it, the treatment that brought it in. Each of these could make a cell tougher. So a fourth strain is needed. It gets the same ring, by the same hands, *without* the gene of X. Its name is the *empty carrier*. @fig:f7-12-four-bars shows all four.

::: figure fig:f7-12-four-bars {fig=f7-12-four-bars width=1 alt="A chart with four bars and three dots on each: with the gene about 51 colonies, without it 1, gene put back 45, empty carrier 1. Under each bar a cell is drawn: with a blue stretch in its chromosome, with a gap, with a gap and a ring that carries blue, and with a gap and an empty ring."}
A rescue in four bars, as an example with made-up numbers. Colonies from 100 cells after a mild warming and then strong heat. Each dot is one culture.
:::

::: example ex:f7-12-four-bars (Read four bars)
These are the numbers of @fig:f7-12-four-bars. They are made up. In the real study, too, the tolerance went with the gene and came back with it.

| Strain | Culture 1 | Culture 2 | Culture 3 | Mean |
| --- | --- | --- | --- | --- |
| with the gene | 52 | 47 | 55 | 51.3 |
| without the gene | 1 | 0 | 2 | 1 |
| gene put back | 44 | 50 | 41 | 45 |
| empty carrier | 1 | 2 | 0 | 1 |

Compare bar 1 with bar 2: the loss costs $51.3 - 1 = 50.3$ colonies in 100. Compare bar 3 with bar 4: the gene brings back $45 - 1 = 44$. So the part $44/50.3 \approx 0.87$ came back, or 87 percent.

Which two bars belong together? Bar 3 is compared with bar 4, because these two differ in the gene and in nothing else. Bar 3 and bar 2 differ in the gene *and* in the ring.
:::

::: evidence ev:f7-12-hsp104-put-back (The gene of Hsp104 put back)
*Question.* Is the missing gene the cause, when yeast without Hsp104 fails to become tolerant to heat?

*Method.* Sanchez and Lindquist gave the normal gene back to the strain that lacked it.

*Control.* The same strain without the gene, and the parent.

*Result.* The strain with the gene put back became tolerant again.

*Rules out.* A hidden second change elsewhere in the DNA as the cause, for the gene of Hsp104 would not mend it.

*Open.* How the protein helps, and how much of it is needed [@sanchez1990]. (Read as an abstract only, which does not name an empty carrier.)
:::

## What the return tells you, and what it does not

Remember the doubts from @sec:a-gene-cut-out. The strain in the freezer may carry a second change. If this change were the reason for the deaths, the gene of X would not help. The neighbour of X may be damaged. The gene of X, put on a ring, does not mend the neighbour. So one experiment answers two doubts at once.

It also has its own weak sides.

*Too much.* A cell can hold many copies of the ring, and then it makes much more X than before. Some faults can be covered by a flood of some other protein. If too much X covers a fault that has nothing to do with X, the bars look the same. So the amount is measured here as well. The best place for the returned gene is its old one.

*Too late.* A gene that was missing while a leaf grew cannot be made up for when the leaf is grown. If nothing comes back, this does not show that the gene was innocent.

*Still no job.* The four bars tell you *that* X was the missing part. They do not tell you what it does.

For that last doubt there is a clever addition. Put back a copy in which one letter was changed so that the protein is made and cannot do its work. If this copy does not rescue the cells, then its *work* was missing, and not some other thing that comes with a stretch of DNA or a lump of protein.

## A rescue after a knockdown

A gene that was turned down can be rescued too, but there is a hitch. The small RNA is still in the cell. If you bring in more of the same gene, its messenger is destroyed like the first one.

The genetic code helps. Most building blocks of a protein can be written with more than one word of three letters. So you can write a gene that gives the *same protein* with *other letters*. The small RNA does not fit it, and its messenger stays whole. If the cells recover now, the loss of the protein was the cause. If they stay ill, the small RNA must have done something else as well. A group of 22 authors set this down in 2006, together with a second way: use several small RNAs that have nothing in common but the target [@echeverri2006].

::: check chk:f7-12-empty-carrier
In a made-up study the four bars are 60, 5, 58 and 52, in the same order as above. What do you conclude about the gene, and what about the ring?
:::

::: check chk:f7-12-no-return
A plant without gene R has crippled roots. The gene is put back in the grown plant, and the roots stay crippled. Name two explanations.
:::
