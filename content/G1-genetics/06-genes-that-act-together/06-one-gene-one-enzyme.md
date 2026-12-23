---
title: One gene, one enzyme
---

The chapter has leaned on one idea at every step: a trait sits at the end of a chain of reactions, and a gene runs each reaction by making an enzyme. That idea was not obvious. For a long time no one knew what a gene did in the cell between the parent and the trait. The experiment that joined the gene to the enzyme used a red bread mould, *Neurospora crassa*, and it was done by George Beadle and Edward Tatum in 1941 [@beadle1941].

*Neurospora crassa* is easy to grow. In the wild it lives on a simple diet: a dish of sugar, a few salts and one vitamin is enough, because the mould builds every other molecule it needs from these. A diet of this kind is a minimal medium. Beadle and Tatum reasoned that the mould builds each molecule through a chain of steps, each run by an enzyme, and that a gene makes each enzyme. If so, a change in one gene should break one enzyme, block one step, and leave the mould unable to build one molecule. The mould would then grow only if that one molecule were added to its food.

So they made mutants. They exposed spores to X-rays to damage genes at random, then grew the survivors. Most grew on the minimal medium as before. But a few would no longer grow on it. Each of these could be rescued by adding a single named molecule to the dish, such as one vitamin or one amino acid. A mutant that needed vitamin B6 added was unchanged in every other way; it had lost the one step that builds vitamin B6. Each mutant was blocked at one step, needed one supplement, and traced back to a change in one gene. One gene, one broken enzyme, one blocked step.

::: definition def:one-gene-one-enzyme (One gene, one enzyme)
The **one-gene-one-enzyme** rule says that each gene carries the instructions for one enzyme, and each enzyme carries one step of a [[biochemical-pathway]]. A change in a gene breaks its enzyme and blocks its step, so the cell cannot build the product of that step. The rule links a gene to a reaction, and it explains why genes act in chains: a chain of steps is a chain of enzymes, and so a chain of genes. Later work widened it to one gene for one protein chain, because some proteins are built from more than one chain, and some genes make products that are not enzymes.
:::

Beadle and Tatum's mutants also showed how to read a chain of steps directly, without a single cross. Norman Horowitz and Adrian Srb worked out the pathway that builds the amino acid arginine in *Neurospora crassa*, using mutants that each needed arginine to grow [@srb1944]. The pathway runs in three steps, through two molecules, ornithine then citrulline, to arginine at the end. @fig:g1-06-neurospora draws it. Each step has its own enzyme and its own gene.

The mutants sorted into three classes, and the class told you which step was broken. One class grew only if arginine itself was added; nothing earlier helped. These mutants were blocked at the last step, so only the final product rescued them. A second class grew on either citrulline or arginine, but not on ornithine; they were blocked at the middle step, so they needed citrulline or anything after it. A third class grew on ornithine, citrulline or arginine; they were blocked at the first step, so any molecule from there on rescued them. The pattern of which supplement rescues which mutant orders the steps of the pathway. A mutant is rescued by its own blocked molecule and by every molecule downstream of it, and by none upstream.

::: figure fig:g1-06-neurospora {fig=g1-06-neurospora width=1 alt="A three-step pathway for building arginine, drawn left to right: a precursor, then an arrow run by gene one to ornithine, then an arrow run by gene two to citrulline, then an arrow run by gene three to arginine. Below the pathway, a table of three mutant classes against three supplements, ornithine, citrulline and arginine. The class blocked at step one grows, marked with a tick, on all three supplements. The class blocked at step two grows on citrulline and arginine but not ornithine. The class blocked at step three grows on arginine only. A note says each mutant is rescued by its own molecule and every one downstream."}
The arginine pathway of *Neurospora crassa* and the three mutant classes. Each gene runs one step. A mutant blocked at a step grows only if a molecule from that step onward is added. The class blocked at the first step grows on any of the three supplements; the class blocked at the last step grows on arginine only. The pattern of rescue reads off the order of the steps.
:::

::: evidence ev:g1-06-beadle (Does one gene make one enzyme that runs one step?)
*Question.* A trait is the end of a chain of chemical steps. Does one gene run one step of the chain, by making one enzyme, or does a gene act on the trait in some looser way?

*Method.* Beadle and Tatum exposed spores of *Neurospora crassa* to X-rays, then grew the survivors on a minimal medium of sugar, salts and one vitamin. They kept the moulds that could no longer grow on it. For each such mutant they added single molecules, one at a time, to find the one supplement that let it grow [@beadle1941].

*Observation.* The unexposed mould and the many survivors that still grew on the minimal medium were the control: a working mould builds every molecule it needs from the simple diet. The mutants that had lost that power were the test.

*Result.* Each mutant was rescued by one named molecule, such as a single vitamin or amino acid. Each traced back to a change in one gene, and each lacked the one enzyme that builds its molecule. Srb and Horowitz then showed that the arginine mutants sort by which step they lack, in the order the steps run [@srb1944].

*Rules out.* It rules out any account in which a gene acts on the whole trait at once, or in a way not tied to a single step. A mutant did not grow poorly on everything; it failed at one named step and was whole in all the rest. One gene maps to one enzyme and one step, not to the trait as a whole.

*Open.* Beadle and Tatum tied a gene to an enzyme, but not yet to the molecule a gene is made of, nor to how an enzyme is built from a gene. That a gene is DNA, and how its sequence sets a protein, is the work of Volume G2.
:::

Now put the whole chapter to work in reverse. @fig:g1-06-ratio-map gathers the four ratios of this chapter against the pathway each one reports. Given a ratio from a real cross, you can read it back to a pathway with three questions. First, do the parts add to sixteen? If they do, two genes are at work. Second, split the ratio into sixteenths, and match each phenotype to the groups $A\_B\_$, $A\_bb$, $aaB\_$ and $aabb$. Third, ask which groups share a phenotype, and that tells you how the genes are joined. Nine to seven joins the last three groups: both genes needed, two steps of one chain. Nine to three to four joins $aaB\_$ to $aabb$, or $A\_bb$ to $aabb$: a recessive genotype switches a step off. Twelve to three to one joins the two $A\_$ groups: a dominant allele switches a step off. Fifteen to one joins all but $aabb$: two genes for one step.

::: figure fig:g1-06-ratio-map {fig=g1-06-ratio-map width=1 alt="A table with four rows, one per ratio. Each row shows the ratio on the left, then the sixteen groups of the dihybrid cross drawn as four blocks of nine, three, three and one, coloured to show which groups share a phenotype, then a short pathway sketch on the right. Row one, nine to seven: the three and three and one are joined into one colour, and the pathway shows two steps both needed. Row two, nine to three to four: the a a B and a a b b groups share a colour, and the pathway shows an early recessive switch off. Row three, twelve to three to one: the nine and the A b b groups share a colour, and the pathway shows a dominant blocker. Row four, fifteen to one: every group but a a b b shares a colour, and the pathway shows two genes at one step."}
The four ratios of the chapter, each read back to its pathway. The colouring shows which groups of the dihybrid cross share a phenotype and so count as one class. Read a ratio by splitting it into sixteenths, matching the groups, and asking which groups fused. The fused groups name the pathway.
:::

This is the skill the chapter was built to teach. A modified ratio is not a new law. It is the plain nine to three to three to one of two genes that sort on their own, with some classes made to look alike by a shared pathway. Read forward, a proposed pathway predicts a ratio. Read backward, a ratio reports a pathway. One gene makes one enzyme, one enzyme runs one step, and the steps in a chain are why two genes so often act together.

::: check chk:g1-06-rescue-order
An arginine mutant of *Neurospora crassa* grows on citrulline or on arginine, but not on ornithine. Which step of the pathway is it blocked at, and why does ornithine fail to rescue it?
:::

::: check chk:g1-06-one-gene-one-enzyme-means
State the one-gene-one-enzyme rule in your own words. Why does it explain why a trait is often the end of a chain of steps?
:::

::: check chk:g1-06-read-a-ratio
A cross of two double heterozygotes gives a ratio of twelve to three to one. Using the three questions of @fig:g1-06-ratio-map, say how many genes are at work, which groups share a phenotype, and whether the masking allele is dominant or recessive.
:::
