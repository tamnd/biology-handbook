---
title: Hair, blood and saliva
---

Look at the hair through a magnifying glass. It is a smooth thread. Living cells in the skin made it, but the cells that you now hold are dead and packed full of fibres. By mass a hair is 65 to 95 percent protein, and most of the rest is water, which it takes from damp air [@robbins2012].

The blood and the saliva are full of water, and their proteins are dissolved in it. Still, one protein stands out in each. In the red cells it is haemoglobin, which gives them their colour. In saliva it is amylase, the protein that cuts starch.

## Three things, one kind of chain

Take one molecule of each out of the crowd. What do you find?

| Thing | Protein | Chains in one molecule | Units in each chain |
| --- | --- | --- | --- |
| hair | a hair keratin, such as K31 | two, wound round each other | 416 in K31 |
| red cell | haemoglobin | four, of two kinds | 141 and 146 |
| saliva | amylase | one | 496 |

The units are the amino acids of Volume F3. You know how two of them join: the carboxyl group of the first reacts with the amino group of the second, water leaves, and a peptide bond is made (@def:f3-15-peptide-bond). The new molecule still has an amino group at one end and a carboxyl group at the other. So a third amino acid can join, then a fourth, and so on for hundreds of steps.

A chain of many amino acids is a polypeptide. A protein is one such chain, or several that hold together, in the shape in which it works. We now need a word for one link of the chain. It is no longer a whole amino acid, because it lost the parts of a water molecule when it joined.

::: definition def:m1-01-residue (Amino acid residue) {lean="none: a term of chemistry, not a statement of mathematics"}
An **amino acid residue** is what is left of an amino acid when it has become a link of a chain. It has its part of the backbone and its whole side chain. The first residue still has a free amino group, and the last has a free carboxyl group. The two ends are called the N end and the C end. A chain is written from the N end, on the left, to the C end.
:::

Between $n$ residues there are $n - 1$ peptide bonds, as there are nine gaps between ten fingers held in a row. So the chain of amylase, with 496 residues, has 495 peptide bonds, and 495 molecules of water left when it was made.

## The same letters in another order

Each of the twenty amino acids has a letter. @fig:m1-01-same-chain shows the first 24 residues of three chains with their letters. The colours sort the side chains into four classes: oily ones, polar ones without a charge, positive ones and negative ones.

::: figure fig:m1-01-same-chain {fig=m1-01-same-chain width=1 alt="Three rows of 24 beads on a string, each row from the N end on the left to the C side on the right. Each bead has a letter. Hair keratin: M P Y N F C L P S L S C R T S C S S R P C V P P. Haemoglobin, beta chain: V H L T P E E K S A V T A L W G K V N V D E V G. Amylase: Q Y S S N T Q Q G R T S I V H L F E W R W V D I. A key gives four classes: oily, polar, positive with a plus sign and negative with a minus sign. After each row stands the number of residues still to come: 392, 122 and 472."}
The first 24 residues of three chains, from the sequences in UniProt [@uniprot2025]. Each bead is one residue. The number at the right says how many more residues follow. The beads are signs and not shapes.
:::

Read the three rows. You find the same letters again and again, in another order and in other amounts. Now count the kinds of amino acid along the whole chains. The keratin K31 uses all twenty. So does amylase. The beta chain of haemoglobin uses nineteen: it has no isoleucine, the residue with the letter I. This answers your first prediction. The three share nearly every kind of unit.

What differs is how often a unit comes and where it stands. Four of the first 24 residues of the keratin are cysteine, C. In the whole chain there are 25 in 416, or 6.0 percent. The beta chain of haemoglobin has 2 in 146, or 1.4 percent. Cysteine carries the thiol group, which can form a bridge to another thiol. A hair has many such bridges between its chains, and Chapter 7, Strong fibres, shows what they do.

## Why the order matters more than the recipe

In the 1830s chemists burned dried proteins and weighed what came out. Gerardus Johannes Mulder, a chemist in the Netherlands, found nearly the same shares of carbon, hydrogen, nitrogen and oxygen in egg white, in blood and in other materials. Mulder thought that one common substance was behind them. In a letter of 10 July 1838 Jöns Jacob Berzelius offered a name for it, *protein*, from a Greek word for "first" [@hartley1951].

The measurement was good, and the conclusion went too far. You can see why with the sequences of today.

::: example ex:m1-01-same-recipe (What would the balance have told Mulder?)
Write down the atoms of each chain from its sequence, and turn them into shares of the mass.

| Chain | C | H | N | O | S |
| --- | --- | --- | --- | --- | --- |
| hair keratin K31 | 51.1 | 6.9 | 17.4 | 22.7 | 1.8 |
| haemoglobin, beta | 54.8 | 7.1 | 17.2 | 20.3 | 0.6 |
| amylase | 53.6 | 6.7 | 17.5 | 21.1 | 1.2 |

The numbers are percent of the mass. For the beta chain the formula is $\mathrm{C_{724}H_{1119}N_{195}O_{201}S_3}$, with a molar mass of \qty{15867}{g/mol}. Its carbon weighs $724 \times 12.011 = 8696$ grams in a mole, and $8696/15867 = 0.548$.

Nitrogen agrees within 0.3 percent, though one chain is part of a rope and one is part of a carrier. Only sulfur differs by a large factor. The elements do not tell you which protein you have.
:::

So the difference lies in the order. How many orders are there? For a chain of one residue you have 20 choices. For each of them you have 20 choices for the second, so $20 \times 20 = 400$ chains of two. For $n$ residues there are $20^n$ chains.

::: example ex:m1-01-how-many-chains (How many chains are possible?)
A chain of three residues can be made in
$$ 20^3 = 8000 $$
ways. For a chain as long as the beta chain of haemoglobin, take the logarithm, because the number is too long to write:
$$ \log_{10} 20^{146} = 146 \times \log_{10} 20 = 146 \times 1.301 = 190. $$
So there are about $10^{190}$ chains of this length. In your body there are about $3 \times 10^{13}$ cells. If each had made a million new chains each second since the Earth was formed, they would have tried about $4 \times 10^{36}$, which is next to nothing beside $10^{190}$.
:::

Only a tiny part of the possible chains has ever existed. The ones in your body are not a fresh throw of the dice. They are made from genes that were copied from your ancestors, with small changes, and the changes that did harm were lost more often. Volume E1 tells how.

## Four levels in one sentence

Books speak of a primary structure, the order of the residues; a secondary, the short coils and flat strands; a tertiary, the fold of the whole chain; and a quaternary, several folded chains together. Haemoglobin has all four, and amylase stops at the third. You need no more of this now: Chapters 3 to 5 take the levels one by one.

::: check chk:m1-01-count-the-bonds
Human insulin has two chains, one of 21 and one of 30 residues. How many peptide bonds are in the molecule? (The chains are also joined by bridges between cysteines, which are not peptide bonds.)
:::

::: check chk:m1-01-which-end
A short piece of chain is written G-A-S. Which residue has the free amino group? Is S-A-G the same molecule?
:::
