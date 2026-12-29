---
title: Inhibitors that do not compete
---

Lithium is the lightest of all metals. Its ion, $\mathrm{Li^+}$, is one small round charge, and it looks like nothing that an enzyme uses as a substrate. Yet salts of lithium change the course of an illness of the mind, bipolar disorder, and people have asked for decades how so plain a thing can do that.

One place where lithium acts is an enzyme of the brain, inositol monophosphatase. It cuts a phosphate off a small sugar-like ring, inositol phosphate, and needs a magnesium ion to do so. In 1980 Lawrence Hallcher and William Sherman purified it from the brains of cattle. Lithium halved its rate at \qty{0.8}{mmol/L} [@hallcher1980]. The surprise came when they varied the substrate.

## A blocker that needs the substrate

The rates followed a pattern in which lithium does little as long as inositol phosphate is scarce, and blocks strongly when there is much of it. More substrate makes the block *worse*. That is the opposite of malonate.

A small change in the bag of beans explains it. Suppose that a blocker can hold on only when the substrate is already in the enzyme, because the place for it is not complete before. Then each red bean brings black ones with it, in a fixed proportion. The more red you add, the more black comes too.

::: definition def:m1-14-uncompetitive (Uncompetitive inhibitor) {lean="none: a name of a kind of molecule"}
An **uncompetitive inhibitor** binds only to the enzyme that already holds its substrate. The complex of the three gives no product as long as the inhibitor is bound.
:::

In symbols the number of black beans is now $[\text{S}]\,[\text{I}]/K_\mathrm{i}$, so

$$v = V_\mathrm{max}\,\frac{[\text{S}]}{K_\mathrm{M} + [\text{S}]\left(1 + [\text{I}]/K_\mathrm{i}\right)}$$ {#eq:m1-14-uncompetitive}

At low substrate the second term of the lower line is small, and the inhibitor hardly shows. At high substrate it rules, and the rate can never pass $V_\mathrm{max}/(1 + [\text{I}]/K_\mathrm{i})$. This answers the second question of the opening: a hundred times more substrate brings such a blocker *in*.

Does this enzyme explain what lithium does for people? That is still open. The enzyme is one of several that the ion slows, and a brain is more than its enzymes.

## A pocket next door

The third way is the simplest to state. A blocker sits in a pocket of its own, does not care whether the substrate is in, and stops the work in both cases.

::: definition def:m1-14-non-competitive (Non-competitive inhibitor) {lean="none: a name of a kind of molecule"}
A **non-competitive inhibitor** binds as well to the free enzyme as to the enzyme with substrate, and stops the reaction in both cases.
:::

You played it with the coin in @lab:m1-14-bag-of-beans. The share that still works is $1/(1 + [\text{I}]/K_\mathrm{i})$, whatever the substrate does:

$$v = \frac{V_\mathrm{max}}{1 + [\text{I}]/K_\mathrm{i}}\cdot\frac{[\text{S}]}{K_\mathrm{M} + [\text{S}]}$$ {#eq:m1-14-non-competitive}

A medicine against HIV works almost like this. The virus brings its genes as RNA and has an enzyme that copies them into DNA, reverse transcriptase. Its building blocks are nucleotides. In 1990 a group at a drug company described nevirapine, a molecule of four small rings that blocks this enzyme.

::: evidence ev:m1-14-pocket-next-door (Where does nevirapine sit?)
*Question.* Does nevirapine take the place of a nucleotide, or does it sit elsewhere?

*Method.* Measure the rate of copying at several concentrations of one nucleotide, dGTP, and at several concentrations of nevirapine. Then grow crystals of the enzyme with nevirapine in it. In a third study, mix enzyme and nucleotide and follow each step within thousandths of a second.

*Control.* Other enzymes that also copy genes with nucleotides: those of related viruses of cats and monkeys, and those of mammals.

*Result.* More dGTP did not undo the block. The inhibition constant was \qty{200}{nmol/L}. None of the other enzymes was blocked [@merluzzi1990]. The crystals showed nevirapine in a pocket close to the active site and not in it [@kohlstaedt1992]. The fast study showed that a nucleotide still binds, even tightly, but the step that joins it to the chain has become slow [@spence1995].

*Rules out.* That nevirapine is a false nucleotide. A false nucleotide would lose the race against much dGTP, and it should also fit the related enzymes.

*Open.* How a thing in the pocket next door slows a step of chemistry. Shifted side chains and a stiffer enzyme are two answers, and both may be right.
:::

The active site of such enzymes is much alike in all of them, because it has to do the same work. A pocket next door does no work, so nothing keeps it the same. It is a place where one enzyme can be hit and its relatives spared. But a mutation in such a pocket costs the virus little, and one changed side chain can shut nevirapine out.

## Read it from the graph

@fig:m1-14-three-patterns puts the three side by side. In each graph the blocker is at twice its inhibition constant.

::: figure fig:m1-14-three-patterns {fig=m1-14-three-patterns width=1 alt="Three graphs of the rate against the substrate. Blue: no blocker; orange, dashed: with a blocker. Panel a, competitive: the orange curve starts lower and comes near to the blue one. Panel b, uncompetitive: the curves start together and move apart. Panel c, non-competitive: the orange curve is one third of the blue one everywhere."}
Three ways to block, calculated from @eq:m1-14-competitive, @eq:m1-14-uncompetitive and @eq:m1-14-non-competitive. Blue: no blocker. Orange: blocker at twice its inhibition constant. The rate is a share of the greatest rate.
:::

::: compare cmp:m1-14-three-patterns (What the blocker leaves of the rate)
| | Competitive | Uncompetitive | Non-competitive |
| --- | --- | --- | --- |
| Binds to | the empty enzyme | the enzyme with substrate | both |
| Greatest rate | the same | smaller | smaller |
| Substrate for half of the new greatest rate | more | less | the same |
| Left at $[\text{S}] = 0.1\,K_\mathrm{M}$, with $[\text{I}] = K_\mathrm{i}$ | 52 % | 92 % | 50 % |
| Left at $[\text{S}] = K_\mathrm{M}$ | 67 % | 67 % | 50 % |
| Left at $[\text{S}] = 9\,K_\mathrm{M}$ | 91 % | 53 % | 50 % |
:::

The middle line of numbers is a trap. With the substrate at $K_\mathrm{M}$ the first two kinds leave the same share. One measurement at one concentration cannot tell them apart. You need at least two, one low and one high.

Two warnings. First, the name always belongs to a pair, a blocker and *one* substrate. Rosuvastatin competes with HMG-CoA, but not with the other substrate of the same enzyme, NADPH [@holdgate2003]. Second, many real blockers bind to both forms of the enzyme but to one of them better. They are called mixed.

## What it means in a cell

In a tube the experimenter sets the substrate. In a cell it flows in from the enzyme before. When a competitive blocker slows the enzyme, substrate collects in front of it until the flow is as it was. So the cell can push such a blocker aside, if it can stand the higher concentration. With the other two kinds the greatest rate itself has fallen. If it is now smaller than the flow, no amount of substrate brings the flow back. Substrate piles up until something else gives way (@exr:m1-14-flow-limit).

::: check chk:m1-14-two-points
An enzyme is measured with and without a new substance. At $[\text{S}] = 0.05\,K_\mathrm{M}$ the substance leaves 91 % of the rate, at $[\text{S}] = 20\,K_\mathrm{M}$ it leaves 34 %. Which kind of blocker is it, and where does it bind?
:::
