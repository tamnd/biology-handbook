---
title: The first fold
---

Cut a slice of raw beef and one of raw chicken breast. The beef is red, and the chicken is pale. Most of the red is not blood. It is myoglobin, a protein that stays inside the muscle cells and holds oxygen there [@pdb101myoglobin].

One myoglobin molecule is small. Its chain has 153 residues, a residue being an amino acid that is part of a chain. In the pocket of the folded chain sits a haem, a flat ring of carbon and nitrogen atoms with one iron atom in the middle. The oxygen sits on the iron. Both words come back in Chapter 9, Haemoglobin takes turns. Here you need them only as a landmark.

## A walk along the chain

@fig:m1-05-first-fold is a drawing of the chain and nothing else. All side chains are left out, except two. Put your finger on the end marked N and go along the ribbon to the end marked C.

::: figure fig:m1-05-first-fold {fig=m1-05-first-fold width=1 alt="A ribbon drawing of sperm whale myoglobin. Eight coiled helices in one colour carry the letters A to H. The haem, a dark flat ring seen almost on edge, stands in a gap between helix E and helix F, with an iron atom at its centre. Histidine 93 of helix F touches the iron from the right. Histidine 64 of helix E points at the iron from the left and leaves a gap."}
Myoglobin of the sperm whale, drawn from the coordinates of entry 1MBN [@watson1969]. The eight helices have the letters A to H in the order of the chain. Two histidines, 64 and 93, stand on the two sides of the iron. The other side chains are left out, and with them the molecule would look solid.
:::

You meet a helix, then a bend, then the next helix. There are eight, and Kendrew's group gave them the letters A to H. The helices hold 118 of the 153 residues, which is about three quarters. The rest are bends, loops and the two ends. There is no beta sheet at all.

The longest helix, H, has 24 residues and is \qty{3.5}{nm} long. That agrees with what Chapter 4, Helices, sheets and turns, gives for one residue in a helix, about \qty{0.15}{nm}. A helix is a stiff rod. So the picture is one of eight rods, tied end to end with short strings, and packed into a bundle.

Now find the answer to your first prediction. Residue 64 lies in helix E and residue 93 in helix F. On the stretched chain, 29 steps of \qty{0.38}{nm} lie between them, about \qty{11}{nm}. In the fold the haem lies between them like a slice of cheese in a sandwich. The nitrogen atom of histidine 93 holds the iron at \qty{0.22}{nm}. The one of histidine 64 is \qty{0.45}{nm} away, on the other face. Numbers that are far apart on the chain are neighbours in space.

::: definition def:m1-05-tertiary-structure (Tertiary structure) {lean="none: a term of biochemistry, not a statement of mathematics"}
The **tertiary structure** of a protein chain is the way in which the whole chain lies in space: where each helix, strand, loop and side chain is, relative to all the others.
:::

The name counts the levels of description. The first level is the order of the amino acids, the [[primary-structure]]. The second is the local pattern, helix or strand, the [[secondary-structure]]. The third is the fold of the whole chain. People use *fold* for the path of the chain, without the details of the side chains.

## Two pictures of one thing

A ribbon is easy to follow, and it misleads. It looks as if the molecule were full of holes. Put the side chains back and hardly any space is left. The bundle is as solid as a ball of clay.

::: example ex:m1-05-ball-and-thread (How big is the ball, and how long is the thread?)
The myoglobin chain has a mass of about \qty{17.2}{kg/mol}. One gram of folded protein fills about \qty{0.73}{cm^3}. So one molecule fills [@erickson2009]
$$ V = 17{,}200 \times 1.212 \times 10^{-3} = 20.8 $$
cubic nanometres. The factor $1.212 \times 10^{-3}$ is \qty{0.73}{cm^3} for each gram, shared among the molecules and written in cubic nanometres.

A ball of this volume has the diameter
$$ d = \left(\frac{6 \times 20.8}{3.14}\right)^{1/3} = 3.41 $$
nanometres. Real myoglobin is a flat box of about $4.6 \times 4.3 \times 2.9$ nanometres, so the ball is a fair first guess.

The stretched thread has 152 steps of \qty{0.38}{nm}, one from each residue to the next. That makes $152 \times 0.38 = 57.8$ nanometres. The thread is $57.8/3.41 = 17$ times as long as the ball is wide.
:::

A factor of 17 is modest. A protein of 1,000 residues has a thread of \qty{380}{nm} and fits in a ball of about \qty{6}{nm}. The volume grows with the number of residues and the width only with its cube root.

## How do we know? A map and a sequence

Nobody can see a protein of \qty{4}{nm} with visible light. Kendrew's group sent X-rays through a crystal, in which millions of molecules stand in the same position. The crystal scatters the rays into thousands of spots. From the strength of the spots, and from crystals with a heavy atom added, a computer calculates a map of the electrons. How that works belongs to Volume M3. What matters here is how much one can trust the map.

::: evidence ev:m1-05-map-and-sequence (Is the chain in the map the real chain?)
*Question.* The first map of 1957 showed thick rods and bends, and no atoms. A later map showed side chains as bumps on the chain. Do these bumps belong to the real protein, or did the group see what they wished to see?

*Method.* The group measured about 400 spots for the first map and about 10,000 for the map of 1960, which was sharp enough to show detail of \qty{0.2}{nm} [@kendrew1958; @kendrew1960; @dechadarevian2018]. They walked along the density and wrote down which amino acid each bump could be.

*Control.* In the United States another group worked on the same protein with no X-rays at all. They cut the chain with enzymes and found the order of the amino acids by chemistry [@edmundson1961]. This is a second way to the same list, and a mistake in the map would not be repeated in the flask.

*Result.* The two lists supported each other. The historian Soraya de Chadarevian writes that the sequence confirmed the atomic structure [@dechadarevian2018]. The rods of the map were alpha helices, as Pauling and co-workers had predicted from models nine years before [@eisenberg2003].

*Rules out.* That the rods and bumps came from an error in the calculation, or from the heavy atoms.

*Open.* A crystal shows the average of many still molecules. It does not show how the chain got there, or how much it moves in water. Section 6 comes back to the second point.
:::

Is a shape in a crystal the shape in the cell? Often it is close. A protein crystal is full of wide channels of water, and many proteins still bind and react inside it. Contacts in the crystal can also hold a molecule back that would move in water [@mozzarelli1996].

::: check chk:m1-05-walk-the-chain
A friend says: "The helices of myoglobin are next to each other in the order A, B, C, D, because the chain runs that way." Look at @fig:m1-05-first-fold. Which helix lies across helix B, in the middle of the bundle? What is wrong with the sentence?
:::

::: check chk:m1-05-what-ribbon-hides
Name two things that a ribbon drawing shows better than a drawing with all atoms, and two that it hides.
:::
