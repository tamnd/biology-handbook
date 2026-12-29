---
title: Neighbours across the chain
---

Take a shoelace and drop it on the table. Some places of the lace touch other places of it, and those touching places are often far apart when you pull it straight. Drop it again, and other places touch. A protein differs from the lace in one point. Each molecule of myoglobin folds with nearly the same places in touch.

So a list of touching places describes a fold. You can write it down with no drawing at all, and a computer can compare two such lists. This section makes one.

## A map of who touches whom

Draw a square. Number the residues from 1 to 153 along the bottom, and again up the left side. Put a dot where residue number $i$ on one axis and number $j$ on the other lie close together in the fold. Such a picture is called a contact map. You need a rule for "close". A usual one is that the two alpha carbons are less than \qty{0.8}{nm} apart and at least four places apart on the chain. @fig:m1-05-contact-map shows the result for myoglobin.

::: figure fig:m1-05-contact-map {fig=m1-05-contact-map width=1 alt="Left: a square map with residue numbers from 1 to 153 on both axes. Dots lie along the diagonal where the helices are, and in several short stripes away from it. Three stripes are named: B and E, A and H, F and H. Right: two rods that cross, one named B and one named E, with six pairs of dots joined by dashed lines at the place where they cross."}
(a) The contact map of myoglobin. A dot means that two alpha carbons are less than \qty{0.8}{nm} apart and at least four places apart on the chain. The letters below are the helices. (b) Where two helices cross, a patch of residues of one touches a patch of the other. The map is computed from entry 1MBN [@watson1969], and panel (b) is a drawing.
:::

Read the map from the diagonal outward. Near the diagonal lie pairs that are neighbours on the chain. A helix makes a thick band there, because each residue is close to the fourth one after it. Far from the diagonal lie the pairs that make the fold. The patch at 25 on one axis and 60 on the other says that helix B lies against helix E. The patch at 10 and 130 says that the first helix touches the last.

There are 262 dots in one half of the map. For 99 of them the two residues are 20 or more places apart. Of the 28 possible pairs of helices, 15 touch and 13 do not. That is an answer to a question that a picture of the molecule leaves vague: which parts hold which.

## What holds the neighbours

Four kinds of force act where two parts of a chain meet. You know them all from Volume F2.

1. *Oily side against oily side.* Leucine, valine, phenylalanine and their like sit where rods meet, away from the water. The [[hydrophobic-effect]] pushes them together.
2. *Shape against shape.* A ridge of one helix lies in the groove of the next. The close fit gives many weak attractions at once.
3. *Hydrogen bonds.* Polar groups that are cut off from the water find a partner inside. A buried group without a partner costs energy, so few such groups are found. The [[hydrogen-bond]] has its home in Volume F2.
4. *Charge against charge.* A lysine near a glutamate can pull at the surface. Inside, charges are rare. In 46 proteins of one chain, 4% of the area hidden inside was charged, against 19% of the area outside [@miller1987].

In some proteins a fifth is added, a covalent bond between two sulfur atoms. Myoglobin has none. Chapter 6, The sequence holds the fold, adds up all these forces. It shows that the sum is surprisingly small.

::: lab lab:m1-05-who-touches-whom (Who touches whom in myoglobin) {kind=data data=fold-coordinates alt="A table with the columns residue number, residue, helix, x, y and z, and beside it a sheet with a square map on which a few dots are drawn."}
You need a spreadsheet and the file `myoglobin.csv` of the data set `fold-coordinates`. It has one row for each of the 153 residues: the number, the name, the letter of the helix, and the position of the alpha carbon in nanometres. The positions are measured ones, from entry 1MBN [@watson1969].

The distance between two points with the coordinates $(x_1, y_1, z_1)$ and $(x_2, y_2, z_2)$ is $\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2 + (z_1 - z_2)^2}$.

1. *Test your formula.* Compute the distance between residue 1 and residue 2, then between 2 and 3, and so on down the table. Each value should lie near \qty{0.38}{nm}. If one does not, look for the fault in your formula first.
2. *The two ends.* How far apart are residues 1 and 153? Compare with the thread of \qty{57.8}{nm}.
3. *Your prediction.* How far apart are residues 64 and 93?
4. *Neighbours of one residue.* Compute the distance from residue 131 to all others. How many are closer than \qty{1}{nm}? Do the same for residue 121. Which of the two lies near the middle of the molecule, and which on a corner?
5. *Two helices.* Make a table with the residues of helix B down the side and those of helix E across the top. Fill in the distances and mark each one below \qty{0.8}{nm}. How many marks do you get, and do they lie in a patch or all over? Which pair is the closest, and which amino acids are they?

Write down each number with its unit. Then do the check below.
:::

::: check chk:m1-05-lab-numbers
Write your five answers from @lab:m1-05-who-touches-whom in one list, each with its unit. Which of them would change if you had chosen \qty{1}{nm} as the limit for a contact in step 5? Then compare the list with the answers.
:::

::: check chk:m1-05-read-the-map
On a contact map of another protein you see a thick band along the diagonal from residue 5 to 20 and one from 30 to 45. A patch lies at 8 on one axis and 42 on the other, and a second patch at 17 and 33. Describe the fold in one sentence. Do the two helices run the same way or opposite ways?
:::

::: check chk:m1-05-lace-and-protein
Why does a contact map made from one molecule of myoglobin fit the next molecule, while a map made from one shoelace does not fit the next throw?
:::
