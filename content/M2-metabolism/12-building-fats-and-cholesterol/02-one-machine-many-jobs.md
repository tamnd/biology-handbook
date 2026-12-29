---
title: One machine, many jobs
---

Think of a workshop with five benches and one half-finished chair. You can carry the chair from bench to bench through a crowded yard. Or you hang it on a crane that stands in the middle and turns. The animal cell has the crane.

In people, pigs and geese all tools for a fatty acid sit on one protein chain, and two such chains make one enzyme. In the pig one chain has 2,512 amino acids and a mass of about 272,000. In most bacteria the same tools are separate small proteins, and they do the same steps in the same order [@nelson2021].

::: definition def:m2-12-fatty-acid-synthase (Fatty acid synthase) {lean="none: a term of biochemistry"}
**Fatty acid synthase** is the enzyme that builds a long fatty acid from acetyl-CoA and malonyl-CoA with electrons from NADPH. In animals it is one large protein chain with many active sites, and it works as a pair.
:::

## One round: join, and take one oxygen away

After the join of Section 1 the third carbon of the chain has a double bond to oxygen. In a fatty acid it has two hydrogen atoms and no oxygen. Three small steps lead from the one to the other. @mech:m2-12-one-round and @fig:m2-12-cycle-strip show the round.

::: mechanism mech:m2-12-one-round (One round of the synthase)
1. *Join.* Two carbons from malonyl-CoA come onto the acid end, and a carbon dioxide leaves. The chain has an oxygen on its third carbon.
2. *Electrons, first pair.* NADPH gives a hydride to this carbon, and the oxygen becomes an OH group.
3. *Water out.* The OH leaves with a hydrogen atom from the carbon beside it. A double bond stays between the second and the third carbon.
4. *Electrons, second pair.* A second NADPH fills the double bond. The chain is smooth again, and two carbons longer.

::: figure fig:m2-12-cycle-strip {fig=m2-12-cycle-strip width=1 panels=4 alt="Four panels with the end of a chain on sulfur. One: the third carbon has a double bond to oxygen. Two: the oxygen is an OH group. Three: water has left, and there is a double bond between carbon atoms. Four: the bond is single."}
What each step changes at the end of the chain. The chain hangs on sulfur the whole time.
:::
:::

Then the round begins again. The chain starts with two carbons and gets two in each round, so sixteen need seven rounds: $2 + 7 \times 2 = 16$. Then a last tool cuts the chain from its sulfur with water. The most common product is palmitate, a [[fatty-acid]] with sixteen carbon atoms and no double bond.

You know each kind of reaction from Volume F3: a Claisen condensation, a [[hydride-transfer]], the loss of water, another transfer of hydride. What is special is how the four are kept together.

::: check chk:m2-12-which-carbon-has-oxygen
A drug stops the step that takes water out. What hangs on the synthase then, and how many carbon atoms has it in the first round?
:::

## The balance of a palmitate

::: example ex:m2-12-balance-of-palmitate (Eight pieces, seven ATP, fourteen NADPH)
*The pieces.* Sixteen carbon atoms need $16/2 = 8$ acetyl groups. One begins the chain as it is. The other seven first become malonyl-CoA.

*ATP.* One for each malonyl-CoA: 7.

*NADPH.* Two in each round, and there are seven rounds: $2 \times 7 = 14$.

*Carbon dioxide.* Seven are put on and seven leave.

*Water.* Seven leave, one in each round, and one is used to cut the chain off: six in all from the synthase.

*In sum.* 8 acetyl-CoA + 7 ATP + 14 NADPH + 6 H⁺ + H₂O → palmitate + 8 coenzyme A + 7 ADP + 7 phosphate + 14 NADP⁺

The charges are those at pH 7, without magnesium. A small program checked every atom and every charge.

*A second way to 14.* Eight molecules of acetic acid, C₂H₄O₂, hold C₁₆H₃₂O₁₆. Palmitic acid is C₁₆H₃₂O₂. So 14 oxygen atoms must go. To take one off as water needs two electrons, which is one NADPH: 14.
:::

To make fat means to take oxygen out and put electrons in. That is why so much energy comes back when it is burned.

::: check chk:m2-12-balance-of-fourteen
Some fatty acids in milk have fourteen carbon atoms. How many acetyl-CoA, ATP and NADPH does one need, from acetyl-CoA in the cytosol?
:::

## A walk through the machine

In 2008 Timm Maier, Marc Leibundgut and Nenad Ban published the structure of the synthase of the pig from X-rays of a crystal [@maier2008]. @fig:m2-12-synthase is drawn from its coordinates.

::: figure fig:m2-12-synthase {fig=m2-12-synthase width=1 alt="Pig fatty acid synthase as a line through its two chains, one plum and one grey. They look like a broad cross with a narrow waist. On the plum half five numbered discs mark the active sites, and arrows lead from 1 to 2, up to 3, 4 and 5, and back to 2. A dashed ball with a short arm hangs beside 3. A bar shows five nanometres."}
The fatty acid synthase of the pig, drawn from entry 2VZ8 [@maier2008]. Every numbered disc sits at the place of one active site, and the arrows show the way of the growing chain. The carrier with its arm was too mobile to be seen in the crystal, so it is a sketch.
:::

The whole enzyme is about 19 nanometres wide and 15 high, between four and five times as wide as a cell membrane is thick. It has two halves, and each half has its own reaction chamber at the side.

Now follow the chain on the plum half.

- *Site 1, the loader.* It takes two carbons (first from acetyl-CoA, later three from malonyl-CoA) and puts them on the carrier.
- *Site 2, the joiner.* The growing chain waits here on the sulfur of a cysteine. The carrier comes with the new piece, and the two are joined. From now on the chain hangs on the carrier.
- *Site 3* gives the first pair of electrons, *site 4* takes the water out, and *site 5* gives the second pair.
- Then the chain is laid back on site 2, and the carrier is free to load again.

What carries it? A small round part of the enzyme, the *acyl carrier*. It holds the chain on a sulfur atom at the end of a thin arm. This arm is the same molecule as the end of coenzyme A (Volume M1, Helpers). So the chain never swims free. It hangs on a [[thioester]] from the first step to the last.

## The arm that swings

How far must the arm reach? It is about 1.8 nanometres long. A loose string of protein, which ties the carrier to the rest, gives up to 3.5 more. So its sulfur can reach places up to about 5.5 nanometres from the point where the string is tied on [@brignole2009].

Now take the ruler. From the last piece of chain that the crystal shows before the string, it is 2.3 nanometres to site 3, 3.0 to site 4 and 5.4 to site 5. All three are within reach, the last one at the edge of it. But to site 2 it is 6.2 and to site 1 it is 6.1. The arm is too short. In the position of the crystal the machine cannot work, so something must bend.

::: evidence ev:m2-12-the-machine-bends (Does the machine bend?)
*Question.* The carrier has to reach all five sites. Does the string stretch, or does the whole enzyme change its shape?

*Method.* Edward Brignole, Stuart Smith and Francisco Asturias spread the synthase of the rat on a thin film and took pictures of thousands of single molecules in an electron microscope [@brignole2009].

*Control.* They compared enzyme at rest with enzyme that was given its pieces, and with mutants in which one site did not work.

*Result.* The molecules did not all look like the crystal. The angle between the upper and the lower part changed by up to about 25 degrees, and the two parts were turned against each other by 80 to 100 degrees. With pieces to work on, more molecules had one chamber opened wide and the other one closed up.

*Rules out.* A stiff frame with a carrier that does all the travelling.

*Open.* How much turning is needed? In 2025 pictures of the human enzyme at work showed the upper part turned by up to 90 degrees [@schultz2025]. Another group found in the same year that a large turn is not required for the join [@choi2025].
:::

::: lab lab:m2-12-open-a-synthase (How far must the chain swing?) {kind=data data=pig-synthase minutes=45}
*Question.* How far apart are the active sites of the pig enzyme, and how far does the end of a chain travel in one round?

*Your prediction.* Look up what you wrote under "Predict". Then guess which two of the five sites lie closest together.

*Steps.*

1. *With a pencil.* The table gives the place of one atom at each site of chain A, in ångström (10 ångström are 1 nanometre). To get a distance, take the differences in x, y and z, square them, add the squares and draw the root. Do it for sites 2 and 3, and for 3 and 4.
2. *With a viewer.* Open entry 2VZ8 in a free viewer on the web, for example Mol* at the Protein Data Bank. Find the residues of the table in chain A, and measure the same distances there.
3. Measure the three that are left: 4 to 5, 5 to 2 and 2 to 1. Then do the same for chain B, whose atoms are in the file `sites.csv`.

| Site | Residue | Atom | x | y | z |
| --- | --- | --- | --- | --- | --- |
| 1, loads | serine 581 | OG | 91.3 | 45.6 | 69.0 |
| 2, joins | cysteine 161 | SG | 25.7 | 77.7 | 47.3 |
| 3, first electrons | tyrosine 2034 | OH | 88.0 | 117.7 | 79.5 |
| 4, takes water out | histidine 878 | NE2 | 60.6 | 118.1 | 59.1 |
| 5, second electrons | threonine 1654 | OG1 | 43.6 | 148.4 | 76.3 |

*From counts to an answer.* From 2 to 3 the differences are 62.3, 40.0 and 32.2. Their squares add up to about 6,518, and the root is 81 ångström. You should also find 34 from 3 to 4, 39 from 4 to 5, 78 from 5 back to 2, and 76 from 2 to 1. So sites 3 and 4 lie closest together, and all five distances are one to two times the thickness of a membrane.

*What could be wrong.* One atom stands for a whole site. The straight line may run through the protein, so the real way is longer. And chain B, which is the same protein, gives values that differ by up to about 7 ångström. So the numbers are good to a nanometre, not to an ångström.
:::

From site 2 through 3, 4 and 5 and back to 2, one round leads the chain about 23 nanometres through the enzyme. After seven rounds that makes about 160. The finished palmitate is about 2 nanometres long, so it has been carried some eighty times its own length, and never let go.

::: check chk:m2-12-half-dead-pair
In one chain of a pair the joiner is destroyed by a mutation, and in the other chain the loader. Suppose that such a pair still makes fat. What must the carrier of one half be able to do?
:::

This machine makes fat in the cytosol, and other enzymes burn fat in the matrix. What keeps the cell from doing both at the same time?
