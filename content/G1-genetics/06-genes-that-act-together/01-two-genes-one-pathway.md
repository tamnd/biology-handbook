---
title: Two genes in one pathway
---

Think about how a flower becomes purple. The purple is a pigment, a molecule that the plant builds. It does not appear in one jump. The plant starts with a colourless molecule that it already has, changes it into a second colourless molecule, and then changes that into the purple pigment. Two steps, two changes, and only at the end is there any colour. Each step is a chemical reaction, and in a cell a reaction of this kind does not happen on its own at any useful speed. It needs an enzyme, a protein that carries one reaction and no other. So the two steps need two enzymes, and each enzyme is made from the instructions in a gene. A chain of reactions, each carried by its own enzyme, is the ordinary way a cell builds the molecules it needs.

::: definition def:biochemical-pathway (Biochemical pathway)
A **biochemical pathway** is a chain of chemical reactions in a cell, in which the product of one reaction is the starting material of the next. Each reaction is carried by its own enzyme, and each enzyme is made from a gene. A pathway turns a starting molecule into a final product through one or more steps, as a colourless molecule becomes a purple pigment through two.
:::

@fig:g1-06-pathway draws the two-step pathway for the flower pigment. Call the first enzyme the product of gene $C$ and the second the product of gene $P$. The colourless starting molecule becomes the first intermediate under enzyme $C$, and the intermediate becomes purple pigment under enzyme $P$. Now ask what the recessive alleles do. A recessive allele $c$ makes an enzyme that does not work, or makes no enzyme at all. A plant that is $cc$ cannot carry the first step, so it never makes the intermediate, and with no intermediate the second step has nothing to work on. The flower stays white. A plant that is $pp$ carries the first step but not the second, so it makes the intermediate and stops there. That plant is white too. Only a plant with at least one working copy of each gene, $C\_P\_$, can run both steps and reach the pigment.

::: figure fig:g1-06-pathway {fig=g1-06-pathway width=0.95 alt="A horizontal pathway of three boxes joined by two arrows. The first box is a white circle labelled colourless start. The first arrow is labelled with the gene C and its enzyme, and leads to a second white circle labelled colourless intermediate. The second arrow is labelled with the gene P and its enzyme, and leads to a purple circle labelled purple pigment. Below the first arrow a note says if c c, this step fails. Below the second arrow a note says if p p, this step fails. A caption says a block at either step leaves the flower white."}
The pigment pathway of a flower, drawn as two steps. Gene $C$ runs the first step and gene $P$ the second. A block at either step, from $cc$ or from $pp$, stops the chain before the pigment and leaves the flower white. Only $C\_P\_$ reaches the purple end.
:::

This is the central idea of the chapter. Two genes that act in the same pathway do not act on their own. The result of gene $P$ depends on whether gene $C$ has done its part first. If gene $C$ has failed, then gene $P$ cannot show what it would do, because the molecule it works on is never made. One gene stands in the way of the other. Geneticists have a word for this.

::: definition def:epistasis (Epistasis)
**Epistasis** is the masking of the effect of one gene by another gene at a different place in the genome. The gene that hides the other is epistatic to it; the gene that is hidden is hypostatic. Epistasis happens when two genes act in one [[biochemical-pathway]]: a block at an early step hides what the alleles of a later gene would have done, because the later step never runs. The word is from Greek roots that mean "standing upon".
:::

Epistasis is not the same as dominance, and the two are easy to confuse. Dominance is about the two alleles of one gene: which of them shows in a heterozygote. Epistasis is about two different genes: how one gene hides the other. In the pigment pathway, $C$ is [[dominant]] over $c$ at its own place, and $P$ is dominant over $p$ at its place. On top of that, the $cc$ genotype is epistatic to gene $P$, because a plant with no working $C$ enzyme is white whatever its $P$ alleles are. Keep the two words apart: dominance acts within a gene, epistasis acts between genes.

Because two genes in a pathway act together, a cross between two double heterozygotes no longer gives four visible classes. The sixteen boxes of the dihybrid square are still there, and they still sort into the groups nine $C\_P\_$, three $C\_pp$, three $ccP\_$ and one $ccpp$, as Chapter 2 showed. What changes is how those groups look. Some of them now share a phenotype, so the eye counts fewer classes than the square has groups. The rest of the chapter is four worked cases of exactly this: four ways for the groups to fuse, and four ratios that result. In each case the trick is the same. Work the ordinary nine to three to three to one first, then ask which groups the pathway makes look alike.

::: principle prin:g1-06-read-the-ratio (A modified ratio is the dihybrid ratio with classes fused) {scope="two genes that assort independently and act in one pathway or on one trait" evidence=ev:g1-06-beadle}
When two genes assort independently, a cross of two double heterozygotes gives the four groups of the 9 : 3 : 3 : 1 pattern in every case. A modified ratio such as 9 : 7 or 9 : 3 : 4 arises only because two or more of these groups share a phenotype and are counted as one. To read a ratio, split it back into sixteenths and match each phenotype to the groups $C\_P\_$, $C\_pp$, $ccP\_$ and $ccpp$. Exceptions: the rule needs the two genes to sort on their own, so it fails for genes that are linked (Chapter 8).
:::

::: check chk:g1-06-pathway-white
In the pathway of @fig:g1-06-pathway, a plant is $CCpp$. Which step does it carry, and which does it fail? Is the flower white or purple, and why?
:::

::: check chk:g1-06-epistasis-not-dominance
A friend says "epistasis is only another word for dominance". Give one sentence that shows the two are different, naming what each one acts on.
:::

::: check chk:g1-06-sixteen-groups
A cross is $AaBb \times AaBb$ with the two genes sorting on their own. Before you know anything about the trait, how many offspring in sixteen are $A\_B\_$, how many $A\_bb$, how many $aaB\_$ and how many $aabb$?
:::
