---
title: Oily inside, wet outside
---

Shake a spoon of oil with a glass of water and set it down. The drops meet, flow together, and after a minute the oil lies on top as one layer. You met the reason in Volume F2: the water does it. Water beside oil is less free than it could be, and when the oil comes together, less water has to stand beside it. This push of the water is the [[hydrophobic-effect|hydrophobic effect]].

Now think of a protein chain in water. Some of its side chains are small pieces of oil: the branched chains of valine, leucine and isoleucine, the ring of phenylalanine. They are tied to a string and cannot float away to the top of the glass. What can they do? They can come together in one place, with the string wrapped round them. **Is that what a folded protein is, an oil drop wrapped in its own string?**

## Look at every side chain

Walter Kauzmann argued in 1959, from the behaviour of small oily molecules in water, that it should be so [@kauzmann1959]. You can test the idea with the coordinates of the 951 atoms of ribonuclease.

Roll a ball of the size of a water molecule over the whole surface of the protein, in the computer. Note for each side chain what share of its surface the ball can touch. Call this the *free share*. It is 0 percent for a side chain that is buried on all sides, and 100 percent for one that is as wet as in an open chain. @fig:m1-06-oily-core shows all 124.

::: figure fig:m1-06-oily-core {fig=m1-06-oily-core width=1 alt="Left: a slice through ribonuclease A with each atom as a disc. The discs of oily side chains fill the middle. Discs of polar and charged side chains lie mostly at the rim. Right: a plot of the free share of each side chain, from 0 to 100 percent, in three columns. Most of the 45 oily ones lie near 0. The 55 polar and the 24 charged ones spread over the whole height. Bars mark the middle values: 6, 48 and 57 percent."}
Ribonuclease A, worked out from entry 7RSA. Left: a slice through the middle, with one disc for each atom except hydrogen. Grey discs belong to the string itself, the backbone. Right: the share of each side chain that water can touch, one dot for each. The bar is the middle value of its column.
:::

::: example ex:m1-06-read-the-dots (What do the dots say?)
*Question.* Do oily side chains lie inside?

*Read.* There are 45 oily side chains, and half of them have a free share of 6 percent or less. For the 55 polar ones the middle value is 48 percent, and for the 24 charged ones 57 percent.

*Look at the buried ones.* Take the side chains with a free share below 5 percent. There are 27: 19 oily, 7 polar and one charged. So 42 percent of the oily side chains are buried this well, 13 percent of the polar ones, and 4 percent of the charged ones.

*Look at the exceptions.* Six oily side chains have more than half of their surface in the water. And one charged side chain, aspartate 14, is buried.

*Answer.* The rule is good and has exceptions. "Oily inside" tells you where a side chain *probably* lies, not where it must lie.
:::

::: definition def:m1-06-hydrophobic-core (Hydrophobic core) {lean="none: a term of biochemistry"}
The **hydrophobic core** is the inside of a folded protein, where oily side chains lie packed against each other with nearly no water between them.
:::

The word *packed* matters. In the slice the discs of the core lie side by side like stones in a dry wall, with few holes.

## What about the string itself?

There is a price for hiding the oil. The string that carries the side chains has an $\mathrm{N{-}H}$ and a $\mathrm{C{=}O}$ in every link, and in open water both hold hydrogen bonds with water. When the string goes through the oily inside, it has to leave the water behind. That costs dearly, unless the string is its own partner. In an [[alpha-helix|alpha helix]] and in a [[beta-sheet|beta sheet]] nearly every $\mathrm{N{-}H}$ holds a $\mathrm{C{=}O}$ of the same protein. Seen from here, the two shapes that Chapter 4, Helices, sheets and turns, builds with paper are ways to bring a string through oil.

How much does each contribute? Nick Pace and co-workers collected measurements on 22 proteins in which one side chain after another had been changed. They estimate that oily side chains give about 60 percent of the stability and hydrogen bonds about 40 percent, and that both numbers are good to about 4 [@pace2011].

## Dig a hole in the core

A look at a finished protein cannot tell you what *holds* it. The test is to take a piece of oil away and see whether the protein gets weaker.

::: evidence ev:m1-06-cavity (Does the oil hold the fold?)
*Question.* Does an oily side chain in the core help to hold the fold, and by how much?

*Method.* Elisabeth Eriksson, Brian Matthews and co-workers took the lysozyme of T4, a virus that attacks bacteria. By a change of the gene they replaced a large oily side chain of the core by the small one of alanine. They did this at six places, one at a time. For each protein they measured how much free energy it takes to open it, and they worked out its structure with X-rays [@eriksson1992].

*Control.* The lysozyme without a change, measured at the same pH of 3.0. The structures were a second control. They showed that each changed protein still had the same fold, so the comparison was fair.

*Result.* Each change made the protein weaker, by 11 to \qty{21}{kJ/mol}. The structures showed a hole where the side chain had been. The larger the hole, the larger the loss.

*Rules out.* That the oily side chains lie in the core only for lack of a better place.

*Open.* In some places the neighbours moved a little and filled a part of the hole.
:::

To see what 11 to \qty{21}{kJ/mol} means you need to know how much there is to lose. That is the next section.

The rule also works the other way round. In 2012 a group used a few such rules, with a computer, to write sequences that exist in no living thing. Oily side chains went where the inside should be, and helices and strands got the right length. The genes were made, and the proteins folded as planned [@koga2012].

::: check chk:m1-06-inside-or-outside
Where do you expect these side chains in a protein that floats in water: valine, lysine, serine, phenylalanine? And valine in a protein of the oily middle of a membrane?
:::

::: check chk:m1-06-swap-in-the-core
In one protein a leucine of the core is changed to alanine, in another to aspartate. Which change does more harm, and why?
:::
