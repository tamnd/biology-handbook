---
title: Turns and loops
---

A hairpin is a wire that goes out, bends and comes back close beside itself. The front end of GB1 does the same. Residues 2 to 8 are a strand, residues 13 to 19 are the next one, and they lie side by side. What happens in the four residues between them?

A chain of a round protein has to turn back again and again. Stretched out, GB1 would be about \qty{19}{nm} long, with 55 steps of 0.34. In the folded protein no two alpha carbons are more than 3.0 nm apart. Many of the places where a chain turns back have a shape that comes back from protein to protein.

## Four residues and a way back

The sharpest common bend takes four residues.

::: definition def:m1-04-beta-turn (Beta turn) {lean="none: a shape of molecules with a cut chosen by convention"}
A **beta turn** is a piece of four residues in which the chain turns back. The alpha carbons of the first and the fourth residue are at most \qty{0.7}{nm} apart, and the two middle residues belong to no helix.
:::

Stretched out, the first and the fourth alpha carbon would be about 1.0 nm apart. So 0.7 is a true bend. In about half of all beta turns the NH of residue 4 forms a hydrogen bond with the CO of residue 1 [@newell2025]. In the alpha helix the bond goes from residue 5 to residue 1. The turn is tighter.

C. M. Venkatachalam worked out in 1968, before many proteins were known, which angles allow such a bond [@venkatachalam1968]. The two common solutions are called type I and type II. @fig:m1-04-turn shows them.

::: figure fig:m1-04-turn {fig=m1-04-turn width=1 alt="Three drawings. Left: two flat arrows side by side that point in opposite directions, joined at one end by a short coloured loop. Middle: four residues that make a turn of the first type, numbered 1 to 4, with a dashed hydrogen bond from the NH of residue 4 to the oxygen of residue 1. Right: a turn of the second type with the same bond, in which the oxygen of residue 2 points to the other side and residue 3 has no side chain."}
Turns. Left: the first hairpin of GB1, residues 2 to 19, from its coordinates (entry 2QMT), with the turn in colour. Middle and right: the two common types of the beta turn, built from their textbook angles. Follow the oxygen of residue 2: it points outward in type I and inward in type II.
:::

The two types differ in one plate, the one between residues 2 and 3. In type II it is turned over by about half a turn. Compare the angles of the middle residues.

| Type | $\phi_2$ | $\psi_2$ | $\phi_3$ | $\psi_3$ |
| --- | --- | --- | --- | --- |
| I | $-60$ | $-30$ | $-90$ | $0$ |
| II | $-60$ | $120$ | $80$ | $0$ |

Look at the last $\phi$ of type II: it is $+80$. A side chain is crowded there, and glycine is not. So we can say in advance which residue should stand at place 3 of a type II turn.

::: evidence ev:m1-04-glycine-in-turns (Does glycine sit where the map says?)
*Question.* If crowding decides, place 3 of a type II turn should be filled with glycine, and place 3 of a type I turn should not.

*Method.* In our ten proteins we looked for all beta turns by the definition above, 242 of them. We sorted them by the angles of the middle residues and counted which residue stands at place 3.

*Control.* The type I turns are the comparison. They have the same length and the same hydrogen bond, and come from the same proteins. A love of glycine for turns as such would show in both types.

*Result.* Of 29 type II turns 24 had glycine at place 3. Of 119 type I turns 2 had it. Glycine makes up 187 of all 2,174 residues, or 8.6 in 100. By chance one would expect 2 or 3 among 29, and about 10 among 119.

*Rules out.* That glycine is common in bends for the only reason that it is small or bends easily. It is common in one place of one type, and in the other type it is rare at that place.

*Open.* Ten proteins are a small set. A study of 102,192 turns gives the same two types as the most common ones, with type I at about 60 in 100 [@newell2025]. Many turns fit neither type well.
:::

Proline fits the other place. At place 2 the angle $\phi$ is $-60$ in both types, and that is where the ring of proline holds it. In our set 27 of the 242 turns had proline there, two and a half times what chance would give.

## Loops are not loose ends

Some stretches between two strands or helices are longer and fit no type. They are called [loops]{.idx}. Most loops of a protein in a crystal have one shape, the same in each molecule. But their angles do not repeat from residue to residue. About half of the residues of round proteins are helix or strand, and turns make up a good part of the rest [@rose2006].

A few pieces of chain have no fixed shape at all, and in X-ray pictures they are blurred or missing. These are called disordered. Loops lie mostly on the surface, and many pockets that bind another molecule are lined by them. Chapter 12, Inside the active site, has examples.

## A walk along GB1

Now you can read a ribbon drawing. A flat arrow is a strand, and its head points to the carboxyl end. A coiled band is a helix. A thin line is everything else. Look at the right part of @fig:m1-04-plate and walk along the chain.

| Residues | Shape | What the chain does |
| --- | --- | --- |
| 2 to 8 | strand 1 | runs through the middle of the sheet |
| 9 to 12 | turn | goes back |
| 13 to 19 | strand 2 | lies antiparallel to strand 1, at the edge |
| 20 to 22 | loop | leaves the sheet and climbs over it |
| 23 to 36 | helix | crosses above the sheet, from one side to the other |
| 37 to 41 | loop | comes down again |
| 42 to 46 | strand 3 | lies at the other edge |
| 47 to 50 | turn | goes back |
| 51 to 55 | strand 4 | antiparallel to strand 3 and parallel to strand 1 |

So the order in the sheet is 2, 1, 4, 3. The helix covers one face of the sheet, and between them lies the oily core. Of 56 residues 24 are strand, 14 are helix, and 18 are turn, loop or end.

::: check chk:m1-04-swap-the-glycine
In a type II turn the glycine at place 3 is changed into a valine. What do you expect for the turn? Would the same change matter as much at place 3 of a type I turn?
:::

::: check chk:m1-04-order-in-the-sheet
Strands 1 and 4 of GB1 are neighbours in the sheet. How many residues lie between the end of strand 1 and the start of strand 4? What does this say about how a sheet is held together?
:::
