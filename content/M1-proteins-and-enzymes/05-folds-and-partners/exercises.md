---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:m1-05-which-level {level=1 kind=context}
Say for each sentence which level of structure it speaks about: first, second, third or fourth.

1. Residue 25 of whale myoglobin is a glycine.
2. Helix E of myoglobin lies across helix B.
3. Residues 125 to 148 of myoglobin form a helix.
4. Ferritin has 24 chains in a hollow ball.
:::

::: exercise exr:m1-05-thread-and-ball {level=1 kind=computation}
A made-up protein is one chain of 300 residues with a mass of \qty{33}{kg/mol}, and it folds into one ball.

1. What is its volume in cubic nanometres?
2. What is the diameter of the ball?
3. How long is the stretched thread, and how many times the diameter is that?
:::

::: exercise exr:m1-05-blocks-of-contacts {level=1 kind=data}
The chain of a made-up protein has 240 residues. Somebody cut the contact map into four stretches of 60 residues and counted the contacts between each two stretches.

| Stretch | 1 to 60 | 61 to 120 | 121 to 180 | 181 to 240 |
| --- | --- | --- | --- | --- |
| 1 to 60 | 95 | 61 | 2 | 0 |
| 61 to 120 | | 88 | 4 | 1 |
| 121 to 180 | | | 91 | 70 |
| 181 to 240 | | | | 102 |

1. How many domains does the protein have, and where does one end and the next begin?
2. How many contacts link the domains?
:::

::: exercise exr:m1-05-two-glycines {level=2 kind=context}
In myoglobin helix B crosses helix E. At the crossing the alpha carbons of residues 25 and 65 are only \qty{0.36}{nm} apart, closer than any other pair of the two helices. Both residues are glycine.

1. Why is it no surprise to find glycine here?
2. Predict what happens to the fold if a phenylalanine takes the place of glycine 25.
3. Which measurement would test your prediction?
:::

::: exercise exr:m1-05-nine-teeth {level=1 kind=data}
A made-up row of eight equal domains is pulled with an atomic force microscope. One curve shows five teeth, \qty{28}{nm} apart, and then a last high peak after which the force falls to zero for good.

1. How many domains unfolded?
2. By how much did the row get longer through unfolding?
3. What was the last peak, most likely? Why are there not eight teeth?
:::

::: exercise exr:m1-05-find-the-domains {level=2 kind=context}
A protein of 400 residues has an unknown fold. A protease is an enzyme that cuts chains, and it cuts loose stretches much faster than folded ones. Plan an experiment with a little protease that tells whether the protein has one domain or two. Say what you would do, what you would compare it with, and what each result would mean.
:::

::: exercise exr:m1-05-move-the-grip {level=2 kind=context}
Researchers join the SH2 domain of GRB2 to the end of a green fluorescent protein. SH2 domains bind tyrosines that carry a phosphate.

1. Predict where the green light collects in a cell in which many tyrosines at the cell membrane have received a phosphate.
2. Name a control that shows that the SH2 domain is the reason.
3. Which property of domains makes the trick possible at all?
:::

::: exercise exr:m1-05-bag-of-protein {level=1 kind=computation}
A made-up protein is dissolved at \qty{5}{g} in each litre at \qty{298}{K}. The osmotic pressure is \qty{155}{Pa}. With a strong detergent that parts and unfolds all chains, a gel shows one single band at \qty{40}{kg/mol}.

1. What is the mass of the molecule?
2. How many subunits does it have?
:::

::: exercise exr:m1-05-gel-and-bag {level=2 kind=data}
The table gives two measurements for four made-up proteins: the mass of the whole molecule in water, and the masses of the chains in a detergent that parts them. All masses are in kilograms for a mole.

| Protein | Whole molecule | Chains |
| --- | --- | --- |
| P | 160 | 40 |
| Q | 150 | 50 and 25, in equal numbers |
| R | 90 | 90 |
| S | 240 | 40 |

1. Give the number and the kinds of subunits of each.
2. Which of the four has no quaternary structure?
3. For protein P a colleague says: "Four domains of 40." Which measurement speaks against it?
:::

::: exercise exr:m1-05-variant-chain {level=2 kind=derivation}
A person has two versions of the H chain of lactate dehydrogenase, H and h, with different charge, and one version of the M chain. Form 1 of the enzyme has four places for H chains, form 2 has three, form 3 has two, form 4 has one and form 5 has none.

1. Show that a form with $n$ places for H chains splits into $n + 1$ bands.
2. Compare with the bands that were found in 1963 [@boyer1963].
3. Which numbers would you expect if the enzyme had three subunits?
:::

::: exercise exr:m1-05-back-to-the-mix {level=2 kind=computation}
In a made-up tissue the five forms of lactate dehydrogenase, from HHHH to MMMM, stand in the proportions 1 to 8 to 24 to 32 to 16. The chains join by chance. How many M chains does the tissue make for each H chain?
:::

::: exercise exr:m1-05-three-kinds {level=3 kind=derivation}
Chains of three kinds, a, b and c, join four at a time by chance and in equal amounts. The place in the molecule does not matter, only the numbers of each kind.

1. How many different molecules are there?
2. Which are the most common, and what part of all molecules is one of them?
3. Find a rule for the number of different molecules with $k$ kinds of chain.
:::

::: exercise exr:m1-05-perfect-ball {level=2 kind=computation}
Take one wrong amino acid in 10,000 places.

1. What is the chance that one ferritin chain of 182 residues has no mistake?
2. What is the chance that all 24 chains of a ball have none?
3. What is the chance that a single chain of 4,368 residues has none? Compare with part 2.
4. So where does the gain of the small chains come from?
:::

::: exercise exr:m1-05-cards-in-a-ring {level=2 kind=derivation}
Each copy of a made-up subunit sits beside the last one, turned by a fixed angle in the plane.

1. For which angles do 3, 4 and 6 copies close a ring?
2. A changed copy turns by 88 degrees and not by 90. What happens at the fourth copy, if the parts are stiff? What if they bend a little?
3. The turned copies also step up by \qty{1}{nm} each. What do they build now?
:::

::: exercise exr:m1-05-crystal-count {level=2 kind=estimation}
A crystal of myoglobin is a cube with a side of \qty{1}{mm}. About half of it is water. Estimate the number of molecules in it. How many would lie along one side?
:::

::: exercise exr:m1-05-rounds {level=2 kind=computation}
Without substrate the lid of adenylate kinase shuts at a rate of 220 per second when it is open, and it opens at a rate of 120 per second when it is shut [@hanson2007].

1. How long does it stay open in the mean, and how long shut?
2. How many times in a second does it go through the whole cycle?
3. Do the same with the stand-ins for substrate, 440 and 160 per second. Which of the two times changed most?
:::

::: exercise exr:m1-05-judge-the-crystal {level=2 kind=context}
A student writes: "The crystal structure of the enzyme with its inhibitor is closed. So the enzyme in the cell is closed, and the open crystal must be damaged." Judge the sentence. Which two pieces of evidence from Section 6 speak against it?
:::

::: exercise exr:m1-05-map-of-your-own {level=3 kind=data}
Use the file `myoglobin.csv` from the data lab.

1. Make the full contact map of myoglobin in a spreadsheet, with 153 rows and 153 columns and the limit of \qty{0.8}{nm}.
2. Count the contacts of each pair of helices. Which pair has the most, and which pairs have none?
3. Repeat with a limit of \qty{0.6}{nm} and of \qty{1}{nm}. Which of your statements stay true, and which depend on the limit?
:::
