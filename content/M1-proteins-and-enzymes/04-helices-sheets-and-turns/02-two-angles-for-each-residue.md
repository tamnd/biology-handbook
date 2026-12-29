---
title: Two angles for each residue
---

Take a folding rule from a tool box. It is made of stiff pieces, and between two pieces is one hinge. The chain of a protein has stiff pieces too, the plates of the last section. But it has two hinges at each joint and not one.

## Two hinges at each alpha carbon

Two plates meet at an alpha carbon. The bond from the nitrogen to the alpha carbon is a single bond, and so is the bond from the alpha carbon to the next carbonyl carbon. Both can turn. No other bond of the backbone turns easily. So the shape of the whole backbone is set by two angles for each residue. @fig:m1-04-two-angles shows them.

::: figure fig:m1-04-two-angles {fig=m1-04-two-angles width=1 alt="Left: a piece of a chain with two grey plates that meet at one alpha carbon. One round arrow turns about the bond from nitrogen to the alpha carbon and is marked phi. The other turns about the bond from the alpha carbon to the next carbon and is marked psi. A side chain, a grey ball, stands on the alpha carbon. Right: two views along the bond from nitrogen to the alpha carbon. At phi minus 60 the side chain R is opposite to the carbon of the plate before. At phi plus 60 the side chain R and the next carbon both stand close to that carbon."}
The two hinges of a residue. Left: two plates meet at an alpha carbon that carries the side chain R. Right: the look along the first hinge, from the nitrogen to the alpha carbon. The upper C is the carbon of the plate before, and the other C belongs to the next plate.
:::

::: definition def:m1-04-torsion-angle (Torsion angle) {lean="none: a term of geometry with a rule of sign; the text gives the picture"}
Look along a bond from the front atom to the back atom. The **torsion angle** of the bond is the angle from the front neighbour to the back neighbour. It is positive when you turn clockwise and negative when you turn the other way. At 0 the two neighbours hide each other.
:::

The torsion angle about the bond from N to $\mathrm{C_\alpha}$ is called $\phi$, the Greek letter phi. The torsion angle about the bond from $\mathrm{C_\alpha}$ to C is called $\psi$, the letter psi. The third angle of the backbone, about the peptide bond, is near 180 degrees and needs no more thought. In a chain stretched to its full length $\phi$ and $\psi$ are both 180.

::: example ex:m1-04-count-the-angles (How many angles set the shape of GB1?)
GB1 has 56 residues. Each has two angles, which would give $2 \times 56 = 112$. But the first residue has no plate before it, so its $\phi$ has no meaning, and the last has no plate after it, so its $\psi$ has none. That leaves
$$ 2 \times 56 - 2 = 110 $$
angles.
:::

## Most pairs of angles do not fit

Now turn the first hinge and watch the side chain. Three things stand on the alpha carbon besides the nitrogen: the side chain, a hydrogen and the next carbonyl carbon. Hydrogen is small, and the other two are large. On the front atom, the nitrogen, one large neighbour stands up: the carbon of the plate before.

At $\phi = -60$ the side chain points away from this carbon, and the small hydrogen takes the crowded side. There is room. At $\phi = +60$ it is the other way round. The side chain and the next carbon stand left and right of the carbon of the plate before, and all three push against each other (@fig:m1-04-two-angles, right).

The amino acids of proteins are of the L form (Volume F3, Chapter 5). In a chain of D amino acids side chain and hydrogen change places, and plus and minus change with them. So the hand of the amino acid decides which half of the angles is open. We need this for the hand of the helix.

The second hinge has its own crowded places, and some pairs of angles bring the oxygen of one plate against the NH or the oxygen of the next. G. N. Ramachandran, C. Ramakrishnan and V. Sasisekharan worked this out in 1963. They treated atoms as hard balls and asked for each pair of angles whether two balls would overlap [@ramachandran1963]. The result is a map with $\phi$ from left to right and $\psi$ from below to above.

::: definition def:m1-04-ramachandran-plot (Ramachandran plot) {lean="none: a kind of graph, not a statement of mathematics"}
A **Ramachandran plot** is a map of a protein in which each residue is one point, with its angle $\phi$ across and its angle $\psi$ up. Both run from $-180$ to $180$ degrees, and the left edge joins the right edge.
:::

## How do we know? A map with empty land

A calculation with hard balls is a prediction. @fig:m1-04-ramachandran shows what measurement gives.

::: figure fig:m1-04-ramachandran {fig=m1-04-ramachandran width=1 alt="Two square maps with phi from minus 180 to 180 degrees across and psi from minus 180 to 180 degrees up. Left: 1,875 residues that are neither glycine nor proline. Most dots crowd into two boxes on the left half, one marked helix near minus 63 and minus 41 and one marked strand near minus 119 and 138; the right half is almost empty. Right: 187 glycines, whose dots lie on both halves of the map."}
The angles of ten proteins measured in fine detail. (a) All residues but glycine and proline. The two boxes hold 84 in 100 of them. (b) Glycine, which has a hydrogen in place of the side chain. Each dot is one residue. The angles are ours, from coordinates of the Protein Data Bank.
:::

::: evidence ev:m1-04-room-decides (Does lack of room empty the map?)
*Question.* Is it the size of the atoms that keeps residues away from most of the map?

*Method.* The hard balls give a map of what fits. Independent of it, the angles are measured in proteins of known structure. Alice Zhou and co-workers compared the two for about 87,000 residues of 850 proteins [@zhou2011]. For this chapter we measured the ten proteins of the last section.

*Control.* Glycine has a second hydrogen where the others have a side chain. It sits in the same chains, in the same water, with the same plates. If the side chain causes the crowding, glycine must be free to go where the others cannot.

*Result.* In our set the box for the helix covers 2.8 percent of the map and the box for the strand 9.4 percent. Each of them holds 786 of the 1,875 residues, by chance the same number. On the right half, where $\phi$ is positive, lie 49 of the 1,875. Of the 187 glycines 111 are there. In the large study hard balls were enough to give the shape of the map.

*Rules out.* A chain that takes all angles with equal ease. Then the right half would hold half of the dots. The plates by themselves do not close the right half either, because glycine has the same plates.

*Open.* Lack of room says where a residue cannot be. Why the dots crowd in some corners of the open land needs hydrogen bonds and water as well.
:::

Two residues stand apart. Glycine has more freedom than any other. Proline has less, because its ring holds the first hinge: in our set its $\phi$ was $-66$ degrees with a standard deviation of 9. Both come back at each bend of the chain.

::: example ex:m1-04-read-the-map (Two residues of GB1 on the map)
Lysine 28 of GB1 has $\phi = -63$ and $\psi = -45$. Leucine 5 has $\phi = -118$ and $\psi = 126$. Where are they on the map?

Lysine 28 lies in the box of the helix, and leucine 5 in the box of the strand. Lysine 50 has $\phi = 56$ and $\psi = 37$. It is on the right half, in the small cloud of the left map. So a residue with a side chain can stand there, but it is rare.
:::

The map has a second use. Someone who builds a model of a protein from X-ray pictures can put each residue on it. A model with many residues on empty land has mistakes, and the places are the ones to look at first [@lovell2003].

::: check chk:m1-04-mirror-map
A chemist makes GB1 from D amino acids only. Where are the two crowded boxes on its map?
:::
