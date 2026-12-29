---
title: The beta sheet
---

Warm a hair in steam and pull it, and it becomes longer. On the X-ray film the spots of the coil fade, and others appear, with a repeat of about 0.33 nm along the hair. The older workers called the first picture alpha and the second one beta. The names of the helix and of the sheet come from there. The protein of a boiled egg gives the beta picture too [@pauling1951globular].

In the same spring of 1951 Pauling and Corey showed what the second picture could be: a chain that is nearly stretched out and lies beside others of its kind [@pauling1951sheet].

## A strand and its neighbours

A chain that is almost stretched has $\phi$ near $-120$ and $\psi$ near $+140$, in the upper left box of the map. Such a stretch is called a [beta strand]{.idx}. It is not a straight line. It goes up and down at each alpha carbon, like a sheet of paper folded into a fan. The side chains follow this zigzag: one points up, the next points down, the third up again.

In a helix the NH of the backbone finds a CO on its own coil. In a strand it cannot, since all neighbours in the chain are too far ahead or behind. The NH and CO groups stick out to the left and to the right. They can bond only to another strand that lies alongside.

::: definition def:m1-04-beta-sheet (Beta sheet) {lean="none: a shape of molecules, described by measured numbers"}
A **beta sheet** is made of two or more nearly stretched pieces of backbone, the strands, that lie side by side. Hydrogen bonds join the NH of one strand to the CO of the next.
:::

The strands of a sheet can be far apart in the chain. In GB1 the first strand, residues 2 to 8, lies in the middle of the sheet. On one side it has residues 13 to 19, which follow soon. On the other side it has residues 51 to 55, from the other end of the protein. A helix is made of neighbours, and a sheet brings together what is distant.

Two neighbour strands can run in opposite directions or in the same direction. @fig:m1-04-sheet shows both, from GB1.

::: figure fig:m1-04-sheet {fig=m1-04-sheet width=1 alt="Three drawings. Above left: two neighbour strands that run in opposite directions, with six dashed hydrogen bonds between them. Above right: two neighbour strands that run in the same direction, with four dashed hydrogen bonds that lean to and fro. Grey arrows show the directions. Below: one strand seen from its edge, a zigzag with side chains that point up and down in turn."}
Neighbour strands in GB1, from its coordinates (entry 2QMT). Left: residues 2 to 8 above and 13 to 19 below, antiparallel. Right: residues 3 to 9 above and 51 to 56 below, parallel. The arrows point from the amino end to the carboxyl end. Below: residues 2 to 8 from the edge of the sheet, with the first atoms of the side chains as grey balls.
:::

- In an [antiparallel]{.idx} pair the arrows point in opposite directions. The bonds stand nearly straight across. They come in pairs: residue 5 gives its NH to residue 16 and takes the NH of residue 16 on its own CO.
- In a [parallel]{.idx} pair the arrows point the same way. The bonds lean to and fro. A residue bonds to two different residues of the neighbour: residue 6 takes part with 52 and with 54.

A pair of antiparallel strands can follow each other with a short bend between them. A parallel pair cannot. The chain has to come back to the same end first, and it needs a longer way for that. In GB1 the helix lies on this way.

::: example ex:m1-04-stretch-a-helix (How much longer is a strand?)
In our ten proteins a residue of a strand advances by 0.337 nm. Take the 14 residues of the helix of GB1, with 13 steps, and stretch them into a strand:
$$ 13 \times 0.337 = 4.4 $$
nanometres. As a helix the same piece is 1.95 nm long. The ratio is $0.337/0.15 = 2.2$. So a hair in which each helix opened into strands would be more than twice as long.
:::

## Two shapes beside each other

::: compare cmp:m1-04-helix-and-sheet (Alpha helix and beta sheet)
| | Alpha helix | Beta sheet |
| --- | --- | --- |
| Angles $\phi$ and $\psi$ | about $-63$ and $-41$ | about $-119$ and $+138$ |
| Rise for one residue | 0.15 nm | 0.34 nm |
| Partner of an NH | the CO four residues before | a CO on another strand |
| Direction of the bonds | along the axis | across the strands |
| Side chains | outward, on all sides | up and down in turn |
| How it can grow | at both ends | at both ends, and at the two edges |
| Example in GB1 | residues 23 to 36 | four strands |
:::

Why these two and few others? Take the demands again. No clash, and each NH and CO with a partner. George Rose and co-workers looked for backbone shapes that can go on without end and meet both demands. They found the helix and the strand, and no third [@rose2006]. A polar group without a partner costs about \qty{21}{kJ/mol} by their estimate. At room temperature a shape that is worse by this amount turns up about twice in 10,000 cases. So a chain that leaves the water has little choice.

The argument explains why the two shapes are common. It does not say that a chain must consist of them. Turns, loops and whole proteins with little helix or sheet exist, and their polar groups bond to water, to side chains or to a metal ion.

## How do we know? The model against the coordinates

::: evidence ev:m1-04-flat-or-twisted (Was the sheet of 1951 right?)
*Question.* The model of 1951 was tested on hair that had been pulled. Are the sheets inside a small round protein the same?

*Method.* We take the coordinates of ten proteins and of GB1 and measure what the model foretold: the rise for one residue, the length of the hydrogen bond, and the direction of neighbour strands.

*Control.* The helices of the same proteins are measured with the same program. They give the rise of 0.151 nm that is known from hair, so the program measures rightly.

*Result.* The model said \qty{0.332}{nm} for the rise. The measured mean of 236 steps is 0.337. The model said 0.275 nm from the nitrogen to the oxygen. The measured mean of 342 bonds is 0.307, a little longer. And in the drawing of 1951 all strands of a sheet lie in one flat layer. In GB1 neighbour strands are turned against each other by about 15 to 17 degrees.

*Rules out.* A flat sheet as the general rule in round proteins.

*Open.* Calculations find the source of the twist inside each strand, in the contacts of the side chains with the backbone [@chou1982]. How much the rest of the protein adds is different from sheet to sheet.
:::

So the paper sheet was right in its bonds and wrong in one feature. Flat sheets exist too, in small number. You meet one in @sec:helices-and-sheets-across-scales.

## The edge that is still free

Look once more at a strand on the rim of a sheet. On its inner side the NH and CO groups have partners. On its outer side they point into the water. A further strand could lie down there, also a strand of another protein molecule.

This happens. In some diseases of the brain, and in a boiled egg, many chains join by such edges and form a clump that does not dissolve again. Jane and David Richardson looked at how natural proteins avoid it. A loop covers the edge, or a proline or a charged side chain stands where a new neighbour would have to lie. Some sheets close to a barrel and have no edge at all [@richardson2002]. Volume M6 treats the diseases.

::: check chk:m1-04-tell-the-pair
Two neighbour strands are joined by a bend of four residues. Are they parallel or antiparallel? Give the reason without a drawing.
:::

::: check chk:m1-04-grow-a-sheet
A helix can become longer only at its two ends. A sheet can grow in another way too. Which one, and why can that be a danger to a protein?
:::
