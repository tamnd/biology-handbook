---
title: A virus with two lives
---

The strain K-12 went from laboratory to laboratory for years. Then Esther Lederberg found that it had a passenger. Mixed with certain other bacteria, it made clear holes in their lawn on a plate. K-12 carried a virus, and nobody had noticed [@lederberg1953]. The virus got the name *lambda*.

Lambda is a [[bacteriophage]], a virus of bacteria (Chapter 1, What genes are made of). It can live in two ways. In the first it makes about a hundred copies of itself, and the cell bursts. In the second it puts its DNA into the DNA of the cell and stays silent.

::: definition def:g2-10-lysogeny (Lysogeny) {lean="none: a term of biology"}
**Lysogeny** is the state in which a bacterium carries the DNA of a phage, copies it with its own at each division, and does not make the phage.
:::

The silent DNA is called a *prophage*, and the bacterium a *lysogen*. The state is steady, but it can end. Give a lysogen a flash of ultraviolet light that damages its DNA. The prophage wakes, makes new phages, and the cell bursts. It is a switch again, made of the parts that you know.

## One protein keeps the peace

Dale Kaiser looked in 1957 for lambda mutants that could no longer be silent. They make clear holes, since no cell survives as a lysogen. Tests with two mutants in one cell put them into three groups. One gene, *cI*, is needed at all times to keep the peace [@kaiser1957]. Ten years later Mark Ptashne isolated its product [@ptashne1967]. It is a protein, the *lambda repressor*. In a lysogen it is nearly the only protein that the prophage makes, and it holds all the others shut.

A second lambda from outside cannot kill a lysogen, and you can say why. The repressor travels, finds the operators on the new DNA and closes them. The lysogen with a second lambda is a partial diploid that nature makes.

## Three small places between two promoters

The heart of the switch is a short piece of lambda DNA. Two promoters lie on it, back to back. From one the polymerase runs to the left and reads *cI*, the gene for the repressor. From the other it runs to the right and reads *cro* and, further on, the genes for making phages. Between them lie three operators, $O_\mathrm{R}1$, $O_\mathrm{R}2$ and $O_\mathrm{R}3$. And two proteins compete for them, the repressor and *Cro*, a small protein of 66 amino acids.

::: evidence ev:g2-10-opposite-order (Two proteins, three places, opposite order)
*Question.* How can two proteins that bind to the same three places have opposite effects?

*Method.* Alexander Johnson, Barbara Meyer and Mark Ptashne cleaned both proteins. They found out which places each protein covers as its amount rises, and which promoter still works [@johnson1978].

*Control.* Both proteins were tested on the same piece of DNA, so a difference between them does not come from the DNA.

*Result.* The repressor takes $O_\mathrm{R}1$ first, then $O_\mathrm{R}2$, and $O_\mathrm{R}3$ last. Cro takes $O_\mathrm{R}3$ first, and the other two only at a higher amount. So a little Cro closes the promoter of *cI* and leaves its own open.

*Rules out.* That the two proteins have different places.

*Open.* The test ran in a tube with pure parts. The cell adds more, such as a loop to a second set of operators far away, which later work found [@dodd2001].
:::

Two more facts make the switch firm. Two pairs of repressors on neighbouring places touch each other and hold each other on the DNA. This is [[cooperative-binding>]], and Cro does not do it [@johnson1979]. So a small fall of the repressor empties the two places together. And the repressor at $O_\mathrm{R}2$ touches the polymerase at the promoter of *cI* and helps it [@meyer1980]. The repressor turns on its own gene. One protein is a brake for one promoter and a helper for the other. @fig:g2-10-lambda-switch shows what follows from this.

::: mechanism mech:g2-10-lambda-switch (From peace to outbreak) {assumes="a lysogen of lambda in E. coli"}
1. Peace. Two pairs of repressors sit on $O_\mathrm{R}1$ and $O_\mathrm{R}2$. They bar the way to *cro*, and they help the polymerase to read *cI*. So the repressor keeps up its own supply.
2. Damage. Broken DNA switches on the protein RecA of the cell. With its help the repressor molecules cut themselves in two. The halves cannot hold on in pairs, and the operators empty.
3. Outbreak. The polymerase reads *cro*. Cro takes $O_\mathrm{R}3$ first, and this closes *cI*. The genes for making phages follow, and the cell bursts.

::: figure fig:g2-10-lambda-switch {fig=g2-10-lambda-switch width=1 alt="Three panels, each with one line of DNA with gene cI at the left, three operators 3, 2, 1 in the middle and gene cro at the right. Panel a: orange repressor pairs on 2 and 1, a full arrow to the left into cI, a dashed arrow to the right. Panel b: cut repressors float above empty operators. Panel c: a small green Cro sits on 3, a dashed arrow to the left, a full arrow to the right into cro."}
The switch of lambda. (a) Peace. (b) After damage the repressor is cut. (c) Cro holds the switch in the other position. The numbers name the three operators. This is a drawing.
:::
:::

How much the last grip of Cro counts when a prophage wakes is open. A later study found that it matters less than people had thought [@dodd2001].

That the repressor is cut was shown by Jeffrey and Christine Roberts in 1975. After ultraviolet light, or a drug that damages DNA, it turned up in two pieces, but only in cells with working RecA [@roberts1975]. John Little then showed with pure proteins that the repressor cuts *itself* [@little1984]. The cell uses the same trick for its own alarm, with another repressor that holds the genes for repair. So the alarm of the host also frees lambda.

## How firm is the peace?

Little and Christine Michalowski measured it. In a culture that nobody disturbs, about one cell in 100,000 switches over. Each such cell sets free about a hundred phages. In cells without RecA, fewer than one in a hundred million go over at a division. So most of the "accidents" in normal cells are small alarms, and not mistakes of the switch [@little2010].

::: example ex:g2-10-free-phages (Phages in a peaceful flask)
Take \qty{1}{mL} of a culture of lysogens, with 100,000,000 cells.

*Cells that switch over.* $10^{8} \times 10^{-5} = 1000$.

*Phages.* $1000 \times 100 = 100000$ in each millilitre. A healthy culture of lysogens always has some phages in it.

*How far must the repressor fall?* A cell holds about 250 chains of it, and the switch turns when 25 to 50 are left [@little2010]. By growth without new repressor there are $250/4 = 62.5$ after two divisions and $250/8 = 31.25$ after three. Cutting does it within one generation.
:::

## How is the first choice made?

When a lambda enters a cell, there is no repressor yet. Lanying Zeng and co-workers watched 1,394 infected cells one by one, with phages that glowed. When one phage had come in, about a third of the cells became lysogens. With more phages for the same cell the share rose [@zeng2010].

Their count fits a simple rule. Each phage in the cell decides for itself, and the cell becomes a lysogen only when *all* its phages decide for silence. The chance that a phage does so rises when more of them share the same space.

::: check chk:g2-10-dna-from-outside
A lysogen of lambda gets the DNA of a second lambda whose three operators are changed, so that no repressor can bind there. What happens to the cell?
:::

::: check chk:g2-10-no-reca
You shine ultraviolet light on lysogens that lack RecA. What happens to the prophage? What does this tell you about the damage and the switch?
:::
