---
title: Oily side chains
---

Pour a spoon of cooking oil into a glass of water, put your hand on top and shake. For a moment the water is cloudy with small drops. Then the drops find each other, grow, and gather at the top. In a minute the oil is back in one piece.

Now imagine that each drop is tied to a string, and that the string also carries grains of salt. The oil still parts from the water, but it pulls the string along. This is the state of nearly every protein.

## Eight that water does not welcome

The oily side chains are made of carbon and hydrogen, with a sulfur atom in one and a nitrogen atom in another. They hold no charge. They make no hydrogen bonds with water, or only one.

*Alanine* has one $\mathrm{CH_3}$ group and fits nearly anywhere. *Valine, leucine and isoleucine* are branched, like small bushes. Leucine and isoleucine have the same atoms, four carbons and nine hydrogens, and differ in where the branch sits.

*Methionine* is a straight and flexible chain with a sulfur atom in it. *Phenylalanine* carries the flat ring of benzene, and *tryptophan* two joined rings with one $\mathrm{NH}$. Tryptophan has the largest side chain of all, and it is the rarest residue in the table of @sec:one-amino-acid-four-groups. *Proline* is oily too and has its place in the next section.

Why do they gather? Recall the [[hydrophobic-effect]] from Volume F2. Water molecules hold on to each other by hydrogen bonds. Around an oily group they have fewer ways to arrange themselves. When two oily groups come together, less of their surface faces the water, and some water molecules are set free. The water does most of the work.

## Measure the oil

"Oily" is a word for a cook. A chemist wants a number. You can get one from two liquids that do not mix. Take water and octanol, an alcohol with a tail of eight carbons, which is a fair copy of an oily place. Add a little of the substance, wait until it has shared itself between the two layers, and measure how much is in each.

A free amino acid would be a bad choice for this, because its two charged ends hold it in the water whatever its side chain is. Jean-Luc Fauchère and Vladimir Pliska therefore closed both ends with small caps, so that each molecule looked like a short piece of chain [@fauchere1983]. Then they compared each one with the capped glycine, whose side chain is a single hydrogen. So what is left belongs to the side chain.

The scale is a logarithm. A value of 1 means that the side chain moves the balance ten times further towards the octanol. A value of $-1$ means ten times further towards the water. Glycine is 0 by the rule. @fig:m1-02-oil-scale shows all twenty.

::: figure fig:m1-02-oil-scale {fig=m1-02-oil-scale width=1 alt="A bar chart with twenty bars, in order from the most oily to the least. The axis runs from minus 1.5 to 2.5. Tryptophan 2.25, isoleucine 1.80, phenylalanine 1.79, leucine 1.70, cysteine 1.54, methionine 1.23, valine 1.22, tyrosine 0.96, proline 0.72, alanine 0.31, threonine 0.26, histidine 0.13, glycine 0, serine minus 0.04, glutamine minus 0.22, asparagine minus 0.60, glutamate minus 0.64, aspartate minus 0.77, lysine minus 0.99, arginine minus 1.01. Hatching and signs mark the kind."}
How oily is each side chain? The bars show how far it moves a capped amino acid from water to octanol, as a logarithm, compared with glycine. Oily side chains are plain, polar ones hatched, and charged ones carry their sign. The values are from Fauchère and Pliska, as stored in the database AAindex [@aaindexfauj].
:::

::: example ex:m1-02-ten-to-the-scale (From the scale to a ratio)
The formula in words: the ratio is ten to the power of the difference between two values on the scale. Leucine has the value 1.70 and glycine 0. So the side chain of leucine moves the balance towards octanol by
$$ 10^{1.70} = 50 $$
times. For aspartate, with $-0.77$, the factor is
$$ 10^{-0.77} = 0.17, $$
so it moves the balance towards the water, by a factor of $1/0.17 = 5.9$.

The two differ by $1.70 + 0.77 = 2.47$, and $10^{2.47} = 295$. The swap of one side chain for another shifts the balance nearly three hundred times.
:::

The same numbers can be read as energy. One unit of the scale is worth about \qty{5.7}{kJ/mol} at \qty{25}{°C}. So a leucine that leaves the water for an oily place gives off about \qty{9.7}{kJ/mol}. That is about half of what a hydrogen bond is worth in Volume F2. One leucine will not hold a protein together. Twenty of them, hidden together, are a force.

## Small changes, tested in pairs

Phenylalanine and tyrosine differ by one $\mathrm{OH}$ group on the ring. The scale falls from 1.79 to 0.96. Valine and threonine have nearly the same shape, but threonine has an $\mathrm{OH}$ where valine has a $\mathrm{CH_3}$. The scale falls from 1.22 to 0.26. Alanine and serine again differ by one $\mathrm{OH}$: from 0.31 to $-0.04$. So each $\mathrm{OH}$ moves the side chain towards water, but not by the same step: 0.83, 0.96 and 0.35. The parts of a side chain do not add up like prices on a bill.

What is measured here, and what is not? The measured thing is the sharing of small molecules between two liquids in a flask. The inside of a protein is no octanol. It is packed more tightly, and it has an order. A second scale in wide use, that of Jack Kyte and Russell Doolittle, was made in another way [@kytedoolittle1982]. The two agree on the ends of the list: isoleucine and leucine are oily, and arginine, lysine and aspartate are not. In between they disagree. Tryptophan stands at the top here, and on the other scale it stands below glycine.

## Oily and charged on the same string

Now take a real chain. @fig:m1-02-lysozyme-chain shows all 129 residues of lysozyme from the white of a hen's egg, each as a bead with its letter [@uniprotlysc]. Lysozyme cuts the wall of bacteria. Look for an oily half and a charged half. There is none.

::: figure fig:m1-02-lysozyme-chain {fig=m1-02-lysozyme-chain width=1 alt="A chain of 129 beads in five rows that snake from the N end at the upper left to the C end. Each bead holds one letter. Beads are oily, polar, positive with a plus sign above, or negative with a minus sign above. The kinds are mixed along the whole chain. A key counts them: 45 oily, 57 polar, 18 that can be positive, 9 that can be negative."}
The chain of hen egg-white lysozyme, one letter for each of its 129 residues. The kinds are mixed along the whole length. The folded protein is not shown.
:::

Count the beads: 45 oily ones, 57 polar ones, and 27 that can carry a charge. The longest stretch without a single oily bead is TNRNTDGSTDYG, twelve beads. Is that a special trick of lysozyme? Add up the kinds in the table of @sec:one-amino-acid-four-groups. The eight oily residues make 42.8 percent of all residues in the database. Aspartate, glutamate, lysine and arginine together make 23.5 percent. In a typical protein about four residues of ten are oil, and more than two of ten are charged.

Here is the answer to the big question of this chapter. The kinds are mixed because the join does not touch the side chain. And the mixture does something. In water, a stretched chain leaves its oil in the wet. The chain cannot part into an oil layer and a water layer, for it is one thread. It can only bend, until much of its oil lies inside and its charges face the water. Chapter 6, The sequence holds the fold, tells how we know. Not each mixture folds. The ones in living cells are those that selection has kept.

::: check chk:m1-02-shake-a-peptide
Two short peptides with capped ends, Ala-Val-Leu and Ala-Asp-Lys, are shaken with water and octanol. Which one goes further into the octanol? Give the reason with values from the scale.
:::

::: check chk:m1-02-methyl-for-oh
In a protein a valine inside the oily part is replaced by threonine. The two have nearly the same shape. By what factor does the balance between oil and water change for this side chain, according to the scale?
:::
