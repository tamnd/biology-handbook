---
title: Pellets in four spins
---

A piece of liver from a rat is ground in cold sugar water. The result looks like chocolate milk. Under a microscope you see hardly a whole cell in it. All the parts are there, swimming free: nuclei, mitochondria, torn pieces of membrane, and ribosomes beyond counting. The mixture is called a *homogenate*.

Each step before the spin has a reason. The grinding is gentle, because it must break the skin of the cell and spare the sacs inside. The sugar holds back the water: in plain water the sacs would swell and burst. The cold slows down enzymes that would digest the parts. A yeast cell has a tough wall, so it needs a harder treatment, and more of its sacs break.

## Four spins

In the 1940s Albert Claude separated grains of 0.5 to 2 micrometres from much smaller ones of 80 to 150 nanometres, and named the small ones *microsomes* [@claude1946]. George Hogeboom, Walter Schneider and George Palade found in 1948 that mitochondria keep their shape in strong sugar water [@hogeboom1948]. Christian de Duve and co-workers in Louvain, Belgium, split the pellet of the mitochondria into a heavy and a light part [@deduve1975]. So their scheme has four spins.

::: mechanism mech:f7-05-four-spins (Four spins, from weak to strong)
1. **About a thousand times gravity.** Nuclei fall, and with them whole cells that the pestle missed. The pellet is called N.
2. **Stronger.** Most mitochondria fall. This is M, the heavy fraction.
3. **Stronger again.** Small mitochondria fall, with sacs of about half a micrometre that differ in their work. This is L, the light fraction.
4. **About a hundred thousand times gravity, for longer.** Now even microsomes and free ribosomes come down. This is P.

The liquid that is left is S. It holds what is dissolved: most enzymes of the [[cytosol>]], sugars and salts. @fig:f7-05-four-spins shows the row.

::: figure fig:f7-05-four-spins {fig=f7-05-four-spins width=1 alt="Four tubes in a row, joined by arrows. The pellet of N holds large nuclei, that of M long mitochondria, that of L small mitochondria and round sacs, and that of P tiny rings and dots. The liquid S is left. A wedge below gets thicker from about 1,000 to about 100,000 times gravity."}
Four spins of one homogenate. After each spin the liquid goes to a new tube, and the next spin is stronger. The parts are not drawn to one scale.
:::
:::

::: definition def:f7-05-differential-centrifugation (Differential centrifugation) {lean="none: the name of a laboratory method"}
**Differential centrifugation** sorts a mixture by a row of spins, each stronger or longer than the one before. After each spin the pellet is kept and the clear liquid goes into the next spin.
:::

## Why no pellet is pure

At the start each kind of particle is spread over the whole tube. When the last mitochondrion arrives, the one that began at the top, smaller particles have been sinking too. Those that began near the bottom are already in the pellet.

::: example ex:f7-05-share-in-pellet (Who else is in the pellet?)
Suppose that a spin ends when the last mitochondrion has arrived. In the liver of a rat mitochondria have about 10,000 svedbergs, and another kind of sac has about 4,400 [@deduve1975]. We take one force for the whole tube. Then the slower sacs have moved over the share
$$ \frac{4400}{10000} = 0.44 $$
of the way. All sacs that began in the lowest 44 percent of the liquid have reached the bottom. So the pellet of the mitochondria holds 44 percent of these sacs. Of the ribosomes with 80 svedbergs it holds $80/10000 = 0.008$, less than one percent.

*Washing.* Stir the pellet in fresh sugar water and spin again. Now 44 percent of the 44 percent come down, $0.44^2 = 0.19$. After two washings it is $0.44^3 = 0.085$.
:::

So a factor of two in speed separates poorly, and a factor of a hundred separates well. De Duve and co-workers made this calculation early [@deduve1975]. They stopped asking for pure pellets. They asked in place of it: how is each enzyme *spread* over all the fractions?

## A name tag for each fraction

A pellet of brown paste shows no label. You need a molecule that sits in one part of the cell and in no other, and that you can measure.

::: definition def:f7-05-marker (Marker of a fraction) {lean="none: a chosen molecule and what it stands for"}
A **marker of a fraction** is a molecule that is found in one part of the cell only, or nearly so. Its amount in a pellet tells how much of this part the pellet holds.
:::

Often it is an enzyme, because an [[enzyme>]] can be measured by what it does. This table has the common ones.

| Part of the cell | Falls mostly in | Marker, liver of a rat | Marker, baker's yeast |
| --- | --- | --- | --- |
| nucleus | N | DNA (no enzyme) | DNA |
| [[mitochondrion>]] | M | cytochrome oxidase | cytochrome oxidase |
| lysosome, a sac that digests | L | acid phosphatase | (yeast has a large vacuole for this work) |
| peroxisome, a sac that uses oxygen | L | urate oxidase, catalase | not used here |
| [[endoplasmic-reticulum>]], torn to microsomes | P | glucose 6-phosphatase | the protein Dpm1 |
| [[cytosol>]] | S | many soluble enzymes | the protein Pgk1 |

Two assumptions stand behind each marker, and de Duve named both. All particles of one kind have about the same content. And each marker has one place only [@deduve1975]. When one of them is false, the marker misleads. Cytochrome oxidase sits firmly in a membrane, so it stays with its mitochondrion even when this breaks. A soluble enzyme leaks out of a torn sac, and then S seems to be its home.

::: pitfall pit:f7-05-force-is-no-name (The force is not the name of an organelle)
In many papers one reads "the pellet of 100,000 g, that is, the endoplasmic reticulum". Susanne Huch and co-workers broke yeast cells and spun them at 1,500, 13,000 and 100,000 times gravity. The marker of the endoplasmic reticulum, Dpm1, was in the pellet of 13,000 [@huch2016]. How large the torn pieces are depends on the cell and on the way in which it was broken. So the marker gives a pellet its name. The force does not.
:::

## Protein X in the pellet

Now take the question that runs through this volume: does protein X rise when yeast gets warm? Protein X is Hsp104. Yeast without its gene does not gain tolerance to heat after a mild warming [@sanchezlindquist1990].

Most tests of such a protein start in the same way. The cells are broken, a spin removes the rubble, and only the clear liquid goes on to the gel. That can fool you. Heat makes some proteins gather in clumps, and clumps fall. Edward Wallace and co-workers warmed yeast cells for some minutes, up to 46 °C, and looked at pellet and clear liquid at 100,000 times gravity. They found 177 proteins that moved to the pellet. Pgk1 was not among them, and Hsp104 stayed mostly in the liquid [@wallace2015].

Imagine the other case. A protein stays the same in amount, but half of it goes into clumps at 37 °C. The clear liquid then shows a fall to one half, and not a single molecule was lost. The rival explanation of every rise or fall in a clear liquid is a *move*. The control: show the pellet too, and a marker for each. Pgk1 must be in the liquid, and Dpm1 must be in the pellet. For X the usual way is safe up to this point. For your own protein somebody must look.

::: check chk:f7-05-share-of-small
A spin ends when the last particle of 2,000 svedbergs has arrived. Which share of the particles of 500 svedbergs is in the pellet? How many washings bring it below 1 percent?
:::

::: check chk:f7-05-dpm1-in-liquid
A blot shows the pellet and the clear liquid of a spin of yeast at 13,000 times gravity. Pgk1 is in the liquid. Dpm1 is in both, half and half. Your protein is in both, too. What can you say about its place?
:::
