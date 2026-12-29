---
title: A jellyfish and a barrel
---

In the summer of 1961 Osamu Shimomura, Frank Johnson and their helpers scooped jellyfish out of the water at Friday Harbor, on the northwest coast of the United States. They wanted to know how the animal makes light. The crystal jelly, *Aequorea victoria*, is as clear as glass. When you touch it, green points light up along its rim.

## A flash in the sink

They cut the rims from the animals and pressed them through gauze. For weeks they looked for the substance that shines, and failed. One day Shimomura threw an extract into the sink. The sink also took the overflow of a tank with seawater, and it flashed bright blue [@asimovgfp].

What was in the seawater? Calcium, among other things. A test with calcium by itself gave the flash. So calcium had to stay away while they worked. From the material of about 10,000 animals Shimomura, Johnson and Yo Saiga prepared a protein that shines when calcium comes, and called it aequorin [@shimomura1962; @asimovgfp].

But the flash was *blue*, and the animal glows *green*. On a column of beads a second protein came off, and it was green. The paper of 1962 has it in a footnote [@asimovgfp]. In 1974 the puzzle was solved: the green protein takes over the energy of the aequorin and gives it out as green light [@asimovgfp]. This is the **green fluorescent protein**, called GFP.

::: definition def:f7-08-gfp (Green fluorescent protein) {lean="none: the name of a protein"}
**Green fluorescent protein** (GFP) is a protein of 238 amino acids from the jellyfish *Aequorea victoria* [@uniprotgfp]. It takes up violet and blue light and gives out green light, and its light-making group is made from three of its own amino acids.
:::

## A lamp made of three links

The red group of haemoglobin, haem, is an extra molecule that enzymes build. If GFP needed such a [[cofactor>]] from the jellyfish, its gene would be of little use elsewhere. Douglas Prasher and co-workers published the gene in 1992 [@prasher1992]. In 1994 Martin Chalfie and co-workers put it into *Escherichia coli* and into a worm, and both glowed green [@chalfie1994]. So nothing found only in the jellyfish is needed. What does the protein need?

::: evidence ev:f7-08-no-helper (What does the green protein need to turn green?)
*Question.* The chain of GFP is made dark. Does the last step to the green group need an enzyme, or air, or neither?

*Method.* Roger Heim, Douglas Prasher and Roger Tsien made GFP in *Escherichia coli* without oxygen. Then they let oxygen in and followed the green light over time [@heim1994].

*Control.* The same protein at different dilutions. If it had to meet an enzyme or a small helper, it would meet it less often in a dilute solution, and the green would come more slowly.

*Result.* Without oxygen the protein stayed dark. With oxygen the green came, with a time constant of about four hours. The dilution did not change this time.

*Rules out.* That an enzyme or a dissolved helper has to be met for this last step. Oxygen is needed, and the protein does the rest by itself.

*Open.* The test looks at the last, slow step. It says less about the steps before it.
:::

The group comes from three neighbours in the chain: serine 65, tyrosine 66 and glycine 67. When the chain has folded, the backbone bites itself: a nitrogen of glycine 67 attacks the carbonyl carbon of serine 65, and a ring of five atoms closes. Then oxygen takes hydrogen away, and the new ring is joined with the ring of tyrosine into one flat system.

## The barrel

In 1996 Mats Ormö and co-workers showed the shape, with crystals and X-rays [@ormo1996]. @fig:f7-08-barrel is drawn from their atoms. Eleven strands stand side by side and close into a barrel. A helix runs through its middle, and halfway along it sits the group, wrapped on all sides.

::: figure fig:f7-08-barrel {fig=f7-08-barrel width=1 alt="Two views of a protein drawn as bands. From the side: a barrel with a wall of slanting green bands. Two bands in front are dashed, and through this window you see a small group of two rings in the middle. From above: the bands form a ring round the group. A bar shows 1 nanometre."}
The barrel of green fluorescent protein, drawn by a program from the atoms of entry 1EMA of the Protein Data Bank. Two strands in front are only dashed, so that you can look in. In the group, red is oxygen and blue is nitrogen. In this entry serine 65 is changed to threonine.
:::

The barrel is about \qty{2.4}{nm} wide and \qty{4.2}{nm} high [@brejc1997]. Its wall helps to explain two things. It keeps most of the water and other molecules away from the group, which in open water would lose its energy as heat. Oxygen does get in, as the experiment shows. And the protein still glows when another protein is joined to its end, because the lamp sits safely inside.

The caption says that one amino acid is changed. This matters. GFP from the jellyfish takes up violet light near 395 nm, and only a little blue near 475 nm. With threonine in place of serine 65 there is one strong hill at 489 nm, where blue lamps are bright [@heim1995; @brejc1997]. The common laboratory protein EGFP carries this change [@fpbase2019]. The protein in the crystal also held selenium in place of the sulfur of its methionines, and it differs from the database sequence at place 80, too.

::: pitfall pit:f7-08-dark-does-not-mean-absent (No green does not mean no protein)
A cell with the gene of GFP is dark. Four explanations fit. The gene is not read. The protein is there and has not folded, or has not yet made its group. There is no oxygen, as in the gut or in a thick lump of cells. Or the inside of the cell is too acidic. Ask for a second way to see the protein, such as the antibody of Chapter 13, and for a cell that must glow.
:::

::: check chk:f7-08-young-protein
Yeast cells switch on a gene for GFP at noon. The protein is made within minutes, and its group needs about an hour in this made-up strain. A picture taken at 12:15 shows no green. What is wrong with the sentence "the gene is off at 12:15"?
:::
