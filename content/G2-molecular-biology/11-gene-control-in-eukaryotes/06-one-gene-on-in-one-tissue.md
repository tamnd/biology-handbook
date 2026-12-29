---
title: One gene on in one tissue
---

In your bone marrow, cells are getting ready to be red blood cells. In a few days each of them fills itself with haemoglobin until there is room for little else. The gene *HBB* gives the beta chain. It is a short gene with 1,608 base pairs between the start of its RNA and the end [@ensembl2026]. In these cells it is one of the busiest genes of the body. In your skin it is silent. All the parts of this chapter come together here.

## Who is at the promoter?

The promoter of *HBB* has boxes, as Chapter 5, Transcription, showed: a TATA box about 30 letters in front of the start, a CCAAT box, and two boxes with the word CACCC. For a long time nobody knew who holds this last word. In 1993 Ira Miller and James Bieker looked for messages that a line of red cell precursors makes and a line of other blood cells does not. One of them told of a protein with three zinc fingers. It binds to CCACACCCT, the box of the globin promoter [@miller1993]. It is called KLF1 now, and in the mouse its message is found only in bone marrow and spleen, where red cells are made.

Open the full table of @lab:g2-11-which-tissue again. *KLF1* has 21.6 messages in a million in human blood, and less than 0.2 in each of the other eight tissues. The factor is as choosy as the gene.

Its hold is choosy too. KLF1 binds the promoter of the adult beta gene eight times better than that of the fetal gene beside it. Put into K562 cells in a large amount, it raised a test gene with the beta promoter about 1,000-fold, and one with the fetal promoter threefold [@donze1995]. GATA1 is a second factor of red cells and works on many of their genes.

## A region that serves a whole family

*HBB* has four relatives beside it on chromosome 11: *HBE1* of the embryo, *HBG2* and *HBG1* of the fetus, and *HBD*, a second adult gene that is little used. All five are read in the same direction. Look again at @fig:g2-11-open-chromatin. The highest peaks do not lie at the genes. They lie together far in front of all of them, about 50,000 base pairs from *HBB*.

What this region does was found by leaving it out and putting it in. When people put the human beta gene into mice with only its own promoter, it was read weakly and by luck, depending on where it landed in the genome. In 1987 Frank Grosveld and co-workers added the far region. Now each copy of the gene gave as much message as the gene of the mouse itself, in red cells only, and at any landing place [@grosveld1987]. In mice that lack the region, the beta gene stays at 1 to 4 percent of its normal level [@sawado2003].

::: definition def:g2-11-locus-control-region (Locus control region) {lean="none: a term of biology"}
A **locus control region** is a group of strong enhancers that gives a whole neighbourhood of genes its full level in one kind of cell, wherever this DNA lies in the genome.
:::

::: example ex:g2-11-to-the-peak (From the far region to the gene)
In the human record the highest peak of K562 has its middle at position 5,280,755 of chromosome 11. *HBB* starts at 5,227,071.

*Distance.* $5280755 - 5227071 = 53684$ base pairs.

*Stretched.* $53684 \times 0.34 = 18253$ nanometres, about \qty{18}{µm}. The gene itself, with 1,608 base pairs, would be \qty{0.55}{µm} long. So the switch lies 33 lengths of the gene away.
:::

## A loop, seen and then made

Enhancers act from far away. Do they come near? In 2002 Bas Tolhuis, Wouter de Laat and co-workers froze the contacts in nuclei of the mouse with a chemical that ties neighbours together. Then they cut the DNA and joined ends that lay side by side. In red cell precursors the far region was often tied to the active globin genes, 40,000 to 60,000 base pairs away, with the silent genes between them looped out. In brain cells the same DNA lay stretched, with no such contact [@tolhuis2002].

But a contact may be a result of reading and not its cause. To decide, you must *make* the loop.

::: evidence ev:g2-11-loop-on-purpose (A loop made on purpose)
*Question.* Does the contact between the far region and the gene help to start the reading, or does it only follow from it?

*Method.* Wulan Deng, Gerd Blobel and co-workers used red cell precursors of mice without GATA1. In these cells the loop is missing and the beta gene is nearly silent. They built zinc fingers that hold the beta promoter and joined them to Ldb1. This protein sits at the far region and binds to others of its kind [@deng2012].

*Control.* The same proteins in cells where the far region was missing on one of the two chromosomes.

*Result.* The loop formed, and the beta gene was read much more, still without GATA1. On the chromosome without the far region nothing changed.

*Rules out.* That the loop is only a result of reading.

*Open.* How long such a contact lasts, and what passes between the two places. In other genes the contact seems short or weak.
:::

Now the parts can be put in order. @fig:g2-11-globin-loop draws three states of one piece of DNA.

::: mechanism mech:g2-11-globin-on (From a packed gene to a busy one) {assumes="a red cell precursor of an adult"}
1. Packed. In most cells the region lies on its spools. The factors are missing, and *HBB* is silent.
2. Opened. In a red cell precursor GATA1 and its partners bind at the far region. Machines move spools aside, and KLF1 takes its box at the promoter.
3. Looped. Proteins at both places hold on to each other, and the DNA between them hangs out as a loop. Polymerase after polymerase starts, and *HBB* is read.

::: figure fig:g2-11-globin-loop {fig=g2-11-globin-loop width=1 alt="Three panels. a, a thread on many beads, with a gene box at the right and a dashed arrow. b, the beads are gone at two places; blue and orange proteins sit at the far region at the left and one at the promoter of the gene. c, the thread forms a large loop with beads, the proteins of both places touch each other, a plum polymerase stands at the gene and a full arrow leads into it, with a teal RNA wave."}
The beta-globin gene in three states: (a) packed, (b) opened, (c) looped and read. This is a drawing. The true loop holds more than 200 nucleosomes.
:::
:::

## The switch before and after birth

Before birth the two fetal genes give the partner of the alpha chain, and their haemoglobin takes oxygen from the blood of the mother. Around birth and in the months after it the reading moves to *HBB*. The far region serves the fetal genes first and *HBB* later. In adults two proteins, BCL11A and LRF, keep the fetal genes closed, each in its own way [@masuda2016]. Their role came to light in part through people who go on making fetal haemoglobin as adults and are well [@basak2016]. Volume G6 follows the control of genes from here with models and numbers, and Volume G7 follows the chromatin.

::: check chk:g2-11-no-klf1
A mouse embryo cannot make KLF1. What do you expect for the message of the adult beta gene? And for the DNA of this gene?
:::

::: check chk:g2-11-skin-with-factors
A student puts much GATA1 and KLF1 into skin cells in a flask. *HBB* is read a little, far below the level in red cell precursors. Name two reasons from this chapter.
:::
