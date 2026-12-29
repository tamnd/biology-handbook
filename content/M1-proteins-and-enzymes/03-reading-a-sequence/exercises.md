---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:m1-03-pick-a-column {level=1 kind=context}
Say for each pair which column you would try first (charge, size or grip) and why.

1. Two proteins of the same mass, with isoelectric points of 5 and 9.
2. Two proteins with an isoelectric point of 6, with masses of 15,000 and 150,000.
3. An enzyme that holds a certain dye tightly, in an extract with hundreds of other proteins of all sizes and charges.
:::

::: exercise exr:m1-03-table-to-fill {level=1 kind=computation}
A made-up purification of an enzyme from yeast cells:

| Step | All protein (mg) | Activity (units) |
| --- | --- | --- |
| extract | 5,000 | 20,000 |
| charge column | 400 | 16,000 |
| grip column | 6 | 12,000 |

Calculate the specific activity, the yield and the gain for each step. Which step gave the larger gain by itself?
:::

::: exercise exr:m1-03-tag-and-count {level=1 kind=context}
A pure protein gets the yellow tag, and hot acid follows. For each result, say how many kinds of chain there are at least.

1. Yellow valine, and lysine with the ring on its side chain.
2. Yellow valine and yellow methionine, in equal amounts.
3. Yellow alanine only, but a gel with SDS shows two bands.
:::

::: exercise exr:m1-03-trypsin-cuts {level=1 kind=context}
The A chain of pig insulin is GIVEQCCTSICSLYQLENYCN, and the B chain is FVNQHLCGSHLVEALYLVCGERGFFYTPKA.

1. Write the pieces that trypsin makes from the two chains after the bridges are broken.
2. How many residues has each?
:::

::: exercise exr:m1-03-overlap-thirteen {level=2 kind=data}
A made-up peptide of 13 residues has serine at its amino end. Trypsin gives EF, GWVK, LYAR and SMK. Chymotrypsin cuts behind F, W and Y and gives ARGW, SMKLY and VKEF.

1. Find the sequence.
2. Which trypsin piece can you place without the second set?
3. A partner loses the piece VKEF. Can the order still be found?
:::

::: exercise exr:m1-03-maximum-gain {level=2 kind=derivation}
A protein makes up the share $s$ of all protein in an extract.

1. Show that the gain in purity cannot be larger than $1/s$.
2. Calculate the largest gain for ovalbumin, with a share of 0.54, and for lysozyme, with 0.035.
3. A study reports a gain of about 40 for lysozyme from egg white with one kind of bead [@show2021]. This is above your limit. Give two reasons why a reported gain can be larger than $1/s$, without anybody cheating.
:::

::: exercise exr:m1-03-gel-mass {level=2 kind=computation}
On a gel with made-up numbers a marker of 80,000 runs \qty{12}{mm} and one of 20,000 runs \qty{42}{mm}. The distance falls on a straight line with the logarithm of the mass.

1. How many millimetres belong to a factor of 2 in the mass?
2. A band stands at \qty{27}{mm}. What is its mass?
3. The rule holds within about 10 percent. Between which masses may the true value lie?
:::

::: exercise exr:m1-03-machine-choice {level=2 kind=computation}
A protein has 129 residues. Your machine has a yield of 0.98 in each cycle, and you can read as long as 0.3 of the chains are in step.

1. How far do you get from the amino end?
2. How many pieces do you need at least for the whole chain, if they could be cut where you like?
3. Trypsin cuts hen lysozyme into 18 pieces, the longest with 23 residues. What share of the chains is still in step at the last residue of this piece, after 23 cycles?
4. Why is one set of pieces still not enough?
:::

::: exercise exr:m1-03-repeat-pairs {level=2 kind=data}
The B chain of insulin is FVNQHLCGSHLVEALYLVCGERGFFYTPKA.

1. Find the three pairs of neighbours that stand in it twice, with their places.
2. Which residues can follow the pair Leu-Val? What does this mean for a chemist who has only pieces of two?
3. Are all pieces of three residues in this chain different? How many are there?
:::

::: exercise exr:m1-03-read-the-ladder {level=2 kind=data}
Another trypsin piece of hen lysozyme is calculated in the same way as in @ex:m1-03-mass-ladder. The lines are 175.12, 288.20, 474.28, 545.32, 673.38, 772.45, 887.47, 988.52, 1045.54.

Masses of residues: G 57.02, A 71.04, V 99.07, T 101.05, L and I 113.08, D 115.03, K 128.09, Q 128.06, W 186.08, R 156.10.

1. Read the piece from its amino end to its carboxyl end.
2. At which step do you need a good instrument, and why?
3. Which residue can you not name for sure?
:::

::: exercise exr:m1-03-blocked-end {level=2 kind=context}
You load a pure protein in the Edman machine. It has one band on the gel, and hydrolysis shows all common residues. The machine shows no letter at all.

1. What is the most likely reason?
2. Propose an experiment that gives you part of the sequence all the same.
3. What would you see if the reason were a machine that is broken? Name a control.
:::

::: exercise exr:m1-03-bridge-hunt {level=2 kind=context}
A made-up protein is one chain with three cysteines, at places 5, 20 and 40. It has one bridge. Trypsin cuts it between all three. Two of the cysteines are joined and the third is free.

1. Which three bridges are possible?
2. You cut with the bridge closed, and you find a piece that falls into two when the bridge is broken. The two parts hold the residues 1 to 9 and 33 to 47. Which bridge was it?
3. Why should the cut be done at a slightly acid pH if possible, or with the free sulfur blocked?
:::

::: exercise exr:m1-03-count-orders {level=2 kind=estimation}
How many different chains of 21 residues can be made from 20 kinds? Suppose that you had one molecule of each, with a mean mass of \qty{110}{g/mol} for each residue. Estimate the mass of the heap in kilograms, and compare it with the mass of the Earth, \qty{6e24}{kg}. Do the same for chains of 30.
:::

::: exercise exr:m1-03-design-the-overlap {level=3 kind=context}
You want the sequence of a chain of 60 residues. You have trypsin, chymotrypsin, an acid that cuts slowly between aspartic acid and proline, an Edman machine that reads 40 residues, and a mass spectrometer. Write a plan with at most six steps. For each step, say what result would show that something went wrong.
:::

::: exercise exr:m1-03-four-insulins {level=3 kind=data}
Look up the insulin of four more animals in UniProt, for example of a chicken, a rabbit, a dog and a horse. Write the residues A8, A9, A10 and B30 next to the table in @sec:one-exact-sequence, and count all other differences. Are the differences spread evenly over the 51 places? Propose an explanation, and say what further data could prove it wrong.
:::
