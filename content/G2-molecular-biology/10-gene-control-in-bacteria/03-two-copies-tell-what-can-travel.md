---
title: Two copies tell what can travel
---

There was a second kind of constitutive mutant. Its *lacI* gene was healthy, and yet it never stopped. The change lay in a short stretch of DNA between *lacI* and *lacZ*, close to the promoter. No protein was missing. How can you tell a broken brake from a broken place to grip?

## A cell with two sets

Bacteria have one copy of each gene. But some carry a small extra ring of DNA, a [[plasmid>]], and the ring can hold a second copy of a few genes.

::: definition def:g2-10-partial-diploid (Partial diploid) {lean="none: a term of genetics"}
A **partial diploid** is a bacterium that carries a second copy of some of its genes, mostly on an extra ring of DNA, while all others are there once.
:::

Now you can ask two questions with one cell. Put a broken gene on one DNA and a healthy one on the other. If the healthy copy repairs the fault, then its product travels: it goes through the cell and works on the other DNA. If it does not repair the fault, then the part works only on the DNA on which it lies. You know the first half of this as [[complementation]] from Volume G1.

We write $I^+$ for a healthy *lacI* and $I^-$ for a broken one, and the same with $Z$. $O^+$ stands for the healthy stretch near the promoter, and $O^\mathrm{c}$ for the changed one that keeps the genes on. A slash parts the two DNAs of the cell.

## Fill in the table

Here is what single copies do. The word *on* means much LacZ, and *off* means hardly any. No glucose is there in any of these flasks.

| Line | Genes | No inducer | With inducer |
| --- | --- | --- | --- |
| 1 | $I^+\,O^+\,Z^+$ | off | on |
| 2 | $I^-\,O^+\,Z^+$ | on | on |
| 3 | $I^+\,O^\mathrm{c}\,Z^+$ | on | on |
| 4 | $I^+\,O^+\,Z^-$ | off | off |

And here are the cells with two DNAs. Copy the table on paper and fill in the eight empty boxes before you read on. Two rules are enough. A LacI protein travels to both DNAs. The stretch $O$ acts only on the genes beside it on its own DNA.

| Line | First DNA | Second DNA | No inducer | With inducer |
| --- | --- | --- | --- | --- |
| 5 | $I^-\,O^+\,Z^+$ | $I^+\,O^+\,Z^-$ | ? | ? |
| 6 | $I^+\,O^\mathrm{c}\,Z^+$ | $I^+\,O^+\,Z^-$ | ? | ? |
| 7 | $I^+\,O^\mathrm{c}\,Z^-$ | $I^+\,O^+\,Z^+$ | ? | ? |
| 8 | $I^-\,O^\mathrm{c}\,Z^-$ | $I^+\,O^+\,Z^+$ | ? | ? |

::: check chk:g2-10-logic-table
1. Fill in lines 5 to 8.
2. Which line shows that LacI travels?
3. Which two lines together show that $O$ does not travel?
:::

@fig:g2-10-partial-diploid shows line 5 and line 6. In line 5 the healthy *lacI* on the second DNA makes the repressor for both, so the cell stops again when lactose is gone. That answers your first prediction. In genetics we say that $I^+$ is [[dominant]] over $I^-$.

::: figure fig:g2-10-partial-diploid {fig=g2-10-partial-diploid width=1 alt="Two cells, each with two lines of DNA. Left cell: the upper DNA has a crossed-out gene I, the lower a healthy one. Repressors from the lower DNA sit on the operators of both, and both arrows are dashed. Right cell: the operator of the upper DNA is changed and empty although repressors are there, and a full arrow leads into its gene Z. The lower DNA is held shut."}
Two partial diploids without an inducer. Left, line 5: one healthy gene *I* makes repressors for both DNAs. Right, line 6: no repressor can hold the changed operator, so the *Z* beside it is read. A dashed arrow means closed, and a full arrow means read.
:::

In lines 6 and 7 you see something new. A changed $O$ keeps on the $Z$ that lies beside it, and it does nothing to the $Z$ on the other DNA. It is dominant, but only for its own neighbours. Geneticists call this *cis-dominant* [@silhavy2016]. A protein could never behave so, because a protein swims. So $O$ is no gene for a protein. It is a place.

::: definition def:g2-10-operator (Operator) {lean="none: a term of molecular biology"}
An **operator** is a short stretch of DNA beside a promoter to which a repressor binds.
:::

::: principle prin:g2-10-travel (What travels and what stays) {scope="a cell with two copies of a control region on two separate pieces of DNA; the product of the gene is not caught at the place where it is made" evidence=ev:g2-10-operator-is-dna}
A change in a gene for a control protein acts on all copies in the cell, and a healthy copy of the gene can make up for a lost one. A change in the place where the protein binds acts only on the genes of the same piece of DNA.

*Exceptions.* A few proteins are so scarce or so unstable that they work mostly near their own gene. And a broken subunit can spoil a mixed protein, so that a healthy copy does not help.
:::

## From a letter in a table to a piece of DNA

In 1967 Gilbert and Müller-Hill turned the letter $O$ into a thing.

::: evidence ev:g2-10-operator-is-dna (The operator is DNA)
*Question.* Does the repressor hold the DNA itself, and does it hold it at the operator?

*Method.* The authors made radioactive repressor and mixed it with DNA of a phage that carried the *lac* genes. Then they spun the mixture in a centrifuge. DNA sinks fast, and a free repressor stays behind [@gilbert1967].

*Control.* They took DNA of the same phage with changed operators, and they added IPTG.

*Result.* The repressor went down with the DNA that had the healthy operator. DNA with a changed operator held it more weakly. With IPTG the repressor let go.

*Rules out.* That the repressor needs RNA, a polymerase or any other part of the cell to find its place. The mixture held repressor and DNA only.

*Open.* This does not show how a hold on the DNA stops the reading.
:::

Six years later Gilbert and Allan Maxam read the letters. The repressor shields a piece of about 27 base pairs from an enzyme that cuts DNA. In its middle stands this [@gilbert1973]:

5'-TGGAATTGTGAGCGGATAACAATT-3'

::: example ex:g2-10-twofold (A word that reads almost the same on both strands)
Turn the piece round and read the other strand from its own 5' end. The start of the first strand is TGGAATTGTGAGC. The start of the other is AATTGTTATCCGC.

*Slide the two over each other.* Put AATTGTGAGC of the first strand on AATTGTTATC of the second. The letters agree at AATTGT, then T stands under G, then A under A, T under G, and C under C. So 8 of 10 letters agree.

*What would chance give?* One in four: $10/4 = 2.5$ letters.

*What follows.* The operator has two halves that are nearly twins, one on each strand. That fits a protein with two like halves, each of which holds one half of the word.
:::

## The repressor on its DNA

In 1996 Mitchell Lewis and co-workers saw the protein on the DNA in a crystal. @fig:g2-10-repressor-on-dna is drawn from their numbers. Two chains hold one piece of DNA, each with a small head in the wide groove. The other two chains hold a second piece. At the far end all four are tied together, so the whole has the shape of a V, here with its point up [@lewis1996].

::: figure fig:g2-10-repressor-on-dna {fig=g2-10-repressor-on-dna width=1 alt="A protein in the shape of a V with its point up, drawn as four thick folded lines, two in dark orange and two in light orange. Each arm of the V ends on a short piece of double helix in two shades of grey-blue, seen from the side. The two pieces of DNA lie about 7 nanometres apart. A bar shows 5 nanometres."}
The lac repressor on two pieces of DNA, drawn from the positions of 1,428 amino acids in the crystal [@lewis1996]. Each arm of the V is a pair of chains and holds one operator. The 5' end of each strand is marked.
:::

Why hold two pieces? The *lac* DNA has three operators. The main one is $O_1$. Two weaker ones, $O_2$ and $O_3$, lie some hundred base pairs to each side. One repressor can hold the main one and a side one at the same time, and the DNA between them forms a loop. Then it is hard to lose: when one arm slips off, the other still holds.

Stefan Oehler and co-workers took the operators away one after another. Without $O_2$ or without $O_3$ the repressor stopped the genes two to three times less well. Without both, it was more than 50 times less well, though the main operator was still there [@oehler1990].

## The whole switch

Now put the parts together, with @fig:g2-10-lac-switch beside the steps.

::: mechanism mech:g2-10-lac-switch (How lactose opens three genes) {assumes="no glucose is there"}
1. No lactose. The repressor holds the operator and bars the way of the polymerase. The genes are closed. Now and then the repressor slips off, and a few molecules of LacZ and LacY are made.
2. Lactose comes. The few LacY let some in, and the few LacZ turn a part of it into allolactose. This inducer binds to the repressor, and the repressor lets go.
3. The polymerase reads *lacZ*, *lacY* and *lacA* into one message, and ribosomes make the three proteins from it. More LacY lets in more lactose.
4. The lactose is eaten. No inducer is left, and the repressor takes the operator again. The old message falls apart within minutes, and the enzyme thins out as the cells grow and divide.

::: figure fig:g2-10-lac-switch {fig=g2-10-lac-switch width=1 alt="Four panels, each with a line of DNA with promoter, operator O and the genes Z, Y and A. Panel a: a repressor sits on O, and a dashed arrow stands at the start. Panel b: small dots, the inducer, fill the repressor, which has left the DNA. Panel c: a plum polymerase reads along the genes, with a wavy message behind it. Panel d: the repressor sits on O again, and short bits of message lie around."}
The *lac* operon without glucose. (a) No lactose. (b) The inducer binds, and the repressor lets go. (c) The genes are read. (d) The lactose is gone. This is a drawing and not to scale: a repressor is shown as one pair of chains, and P is the promoter.
:::
:::

Step 3 feeds step 2: more carrier brings more inducer. @sec:how-much-message-and-for-how-long shows what this does to a single cell.

::: check chk:g2-10-new-mutant
A new mutant never makes LacZ, not with IPTG either. You add a DNA with $I^+\,O^+\,Z^+$, and the cell still makes none. What could be wrong with the *lacI* gene of the mutant?
:::
